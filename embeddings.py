"""Embedding backends.

`gemini` uses google-genai (batched, retry with exponential backoff).
`hash` is a deterministic offline fallback: 384-dim bag-of-words feature hashing
(stopword-filtered, sublinear tf, positive buckets), L2-normalized.

ponytail: hash backend is lexical only (no semantics). Upgrade path: set
GEMINI_API_KEY and re-ingest; no other module changes.
"""
import hashlib
import math
import re
import time

import config

DIM = 384
_TOKEN_RE = re.compile(r"[a-z0-9]+")

# Function words carry no retrieval signal; dropping them sharpens lexical similarity.
_STOPWORDS = frozenset(
    """yang dan di ke dari untuk dengan pada ini itu apa apakah bagaimana cara saya kami kita anda kamu
    kak min mba bang berapa siapa kapan mana dimana mengapa kenapa adalah ialah atau oleh akan sudah belum
    juga tidak bukan ada bisa dapat harus agar supaya jika kalau maka dalam sebagai tentang nya pun sih
    dong ya kah lah the a an of is to in and or for on with how what do does""".split()
)


def _features(text: str) -> dict[str, float]:
    """Bag-of-words features (normalized word unigrams) with sublinear tf."""
    counts: dict[str, int] = {}
    for token in _TOKEN_RE.findall(text.lower()):
        if token in _STOPWORDS or len(token) < 2:
            continue
        counts[token] = counts.get(token, 0) + 1
    return {tok: 1.0 + math.log(n) for tok, n in counts.items()}


def embed_hash(text: str) -> list[float]:
    """Deterministic 384-dim hashed BoW embedding, L2-normalized (unit length)."""
    vec = [0.0] * DIM
    for feature, weight in _features(text).items():
        digest = hashlib.blake2b(("w:" + feature).encode("utf-8"), digest_size=8).digest()
        vec[int.from_bytes(digest[:4], "big") % DIM] += weight
    norm = math.sqrt(sum(v * v for v in vec))
    if norm == 0.0:
        # No known tokens (e.g. "resep rendang"): a dedicated unit bucket so the
        # vector is defined without colliding with real word buckets.
        digest = hashlib.blake2b(b"\x00empty", digest_size=8).digest()
        vec[int.from_bytes(digest[:4], "big") % DIM] = 1.0
        return vec
    return [v / norm for v in vec]


def _embed_gemini(texts: list[str], batch_size: int = 50) -> list[list[float]]:
    from google import genai  # lazy import: offline mode never needs the SDK

    client = genai.Client(api_key=config.GEMINI_API_KEY)
    out: list[list[float]] = []
    total = len(texts)
    for start in range(0, total, batch_size):
        batch = texts[start : start + batch_size]
        last_err = None
        for attempt in range(5):
            try:
                resp = client.models.embed_content(model=config.EMBED_MODEL, contents=batch)
                out.extend(list(e.values) for e in resp.embeddings)
                last_err = None
                break
            except Exception as err:  # network, 429, bad key...
                last_err = err
                text = str(err)
                wait = 45 if ("429" in text or "RESOURCE_EXHAUSTED" in text) else 2**attempt
                time.sleep(wait)
        if last_err is not None:
            raise RuntimeError(f"Gemini embedding failed after 5 attempts: {last_err}")
        print(f"embedded {min(start + batch_size, total)}/{total}", flush=True)
        # Free tier caps embed_content at 100 items/min: pace to ~90 items/min.
        time.sleep(60.0 * len(batch) / 90.0)
    return out


_local_model = None


def _embed_local(texts: list[str], batch_size: int = 64) -> list[list[float]]:
    """fastembed ONNX backend (no API quota). Model is loaded once per process."""
    global _local_model
    if _local_model is None:
        from fastembed import TextEmbedding

        _local_model = TextEmbedding(model_name=config.LOCAL_EMBED_MODEL)
    out: list[list[float]] = []
    for start in range(0, len(texts), batch_size):
        for vec in _local_model.embed(texts[start : start + batch_size]):
            values = [float(x) for x in vec]
            norm = math.sqrt(sum(v * v for v in values)) or 1.0
            out.append([v / norm for v in values])
    return out


def embed_texts(texts: list[str]) -> list[list[float]]:
    """Embed texts with the configured backend (hash when OFFLINE or no key)."""
    if config.EMBED_MODE == "gemini":
        return _embed_gemini(texts)
    if config.EMBED_MODE == "local":
        return _embed_local(texts)
    return [embed_hash(t) for t in texts]
