"""RAG pipeline: retrieve from ChromaDB, then answer with Gemini or offline extractive fallback."""
import re
import time

import config
from embeddings import embed_texts

REFUSAL = "Maaf, informasi tersebut tidak ditemukan dalam dokumen laboratorium yang tersedia."

SYSTEM_PROMPT = """Anda adalah asisten Laboratorium Komputer Program Studi Sistem Informasi UIN Alauddin Makassar.
Aturan wajib:
1. Jawab HANYA berdasarkan KONTEKS yang diberikan. Jangan memakai pengetahuan di luar konteks.
2. Setiap klaim wajib menyebutkan nama file sumber dan nomor halaman, contoh: (lab-sop-peminjaman.md, hal. 1). Jika halaman tidak ada, tulis nama file saja.
3. Untuk troubleshooting, gunakan langkah bernomor yang berurutan.
4. Jika pertanyaan di luar topik laboratorium atau konteks sama sekali tidak memuat jawabannya, tulis persis: "tidak ditemukan dalam dokumen".
5. Jika pertanyaan singkat atau ambigu, JANGAN menolak: jawab memakai panduan paling relevan dari konteks, sebutkan asumsi yang dipakai, dan minta detail tambahan bila perlu.
6. Jangan mengarang aturan, angka, nama alat, atau prosedur yang tidak tertulis di konteks.
7. Jawab dalam Bahasa Indonesia yang ringkas dan jelas."""

_SENTENCE_RE = re.compile(r"(?<=[.!?])\s+")
_TOKEN_RE = re.compile(r"[a-z0-9]+")
_STOP = frozenset(
    "yang dan di ke dari untuk dengan pada ini itu apa apakah bagaimana cara saya kami kita anda kamu berapa "
    "siapa kapan mana dimana mengapa kenapa adalah ialah atau oleh akan sudah belum juga tidak bukan ada bisa "
    "dapat harus agar supaya jika kalau maka dalam sebagai tentang nya pun ya kah lah".split()
)

_collection = None


def _keyword_overlap(question: str, text: str) -> float:
    """Share of question content words that appear in the chunk (0..1)."""
    q = {t for t in _TOKEN_RE.findall(question.lower()) if t not in _STOP and len(t) > 2}
    if not q:
        return 0.0
    # Substring match catches Indonesian affixes: "pinjam" -> "peminjaman".
    lowered = text.lower()
    return sum(1 for t in q if t in lowered) / len(q)


def _get_collection():
    global _collection
    if _collection is None:
        import chromadb

        client = chromadb.PersistentClient(path=str(config.CHROMA_DIR))
        try:
            _collection = client.get_collection(config.COLLECTION_NAME)
        except Exception:
            # Fresh clone or clean deploy: build the vector store on first use.
            import ingest

            chunks, _ = ingest.build_chunks()
            ingest.ingest(chunks)
            client = chromadb.PersistentClient(path=str(config.CHROMA_DIR))
            _collection = client.get_collection(config.COLLECTION_NAME)
    return _collection


def _retrieve(question: str, top_k: int | None = None) -> list[dict]:
    """Hybrid retrieval: dense pool from Chroma, reranked with lexical overlap."""
    top_k = top_k or config.TOP_K
    vec = embed_texts([question])[0]
    # Wide pool so exact keyword matches the embedding model ranks low still surface.
    res = _get_collection().query(
        query_embeddings=[vec],
        n_results=max(top_k * 10, 50),
        include=["documents", "metadatas", "distances"],
    )
    hits: list[dict] = []
    for text, meta, dist in zip(res["documents"][0], res["metadatas"][0], res["distances"][0]):
        score = 1.0 - float(dist)  # cosine space: distance = 1 - similarity
        lex = _keyword_overlap(question, text)
        if score < config.SIM_THRESHOLD and lex < 0.5:
            continue
        page = int(meta.get("page", -1))
        hits.append(
            {
                "text": text,
                "source": meta.get("source", "?"),
                "page": page if page > 0 else None,
                "section": meta.get("section", ""),
                "score": round(score, 4),
                "rank": round(0.7 * score + 0.3 * lex, 4),
            }
        )
    hits.sort(key=lambda h: -h["rank"])
    return hits[:top_k]


def _format_context(hits: list[dict]) -> str:
    blocks = []
    for i, h in enumerate(hits, 1):
        page = f", hal. {h['page']}" if h["page"] else ""
        blocks.append(f"[Konteks {i}] Sumber: {h['source']}{page} | Bagian: {h['section']}\n{h['text']}")
    return "\n\n".join(blocks)


def _llm_gemini(question: str, hits: list[dict]) -> str:
    """Gemini generation: temperature 0.2, 3 attempts with exponential backoff, then raise."""
    from google import genai

    client = genai.Client(api_key=config.GEMINI_API_KEY)
    contents = f"KONTEKS:\n{_format_context(hits)}\n\nPERTANYAAN: {question}"
    last_err = None
    for attempt in range(3):
        try:
            resp = client.models.generate_content(
                model=config.LLM_MODEL,
                contents=contents,
                config=genai.types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT, temperature=0.0
                ),
            )
            return (resp.text or "").strip()
        except Exception as err:  # network, 429, bad key...
            last_err = err
            time.sleep(2**attempt)
    raise RuntimeError(f"Gemini generation failed after 3 attempts: {last_err}")


def _offline_answer(question: str, hits: list[dict]) -> str:
    """Extractive fallback: 2-3 best-matching context sentences, each with a citation."""
    q_tokens = {t for t in _TOKEN_RE.findall(question.lower()) if t not in _STOP and len(t) > 1}
    candidates: list[tuple[float, int, int, str, dict]] = []
    seen: set[str] = set()
    for rank, hit in enumerate(hits[:3]):
        for pos, sent in enumerate(_SENTENCE_RE.split(hit["text"])):
            sent = sent.strip()
            if len(sent) < 20 or sent.endswith("?"):
                continue  # FAQ headings are questions; the answer sentences carry the facts
            key = sent.lower()[:80]
            if key in seen:  # same sentence duplicated across FAQ and SOP
                continue
            seen.add(key)
            s_tokens = set(_TOKEN_RE.findall(sent.lower()))
            overlap = len(q_tokens & s_tokens)
            # Chunk score breaks ties; earlier chunks/sentences win remaining ties.
            score = overlap * 10 + hit["score"] - rank * 0.1 - pos * 0.01
            candidates.append((score, rank, pos, sent, hit))
    candidates.sort(key=lambda c: -c[0])
    picked = sorted(candidates[:3], key=lambda c: (c[1], c[2]))
    if not picked:
        return "[mode offline] " + REFUSAL
    lines = []
    for _, _, _, sent, hit in picked:
        page = f", hal. {hit['page']}" if hit["page"] else ""
        lines.append(f"- {sent} (Sumber: {hit['source']}{page})")
    return "[mode offline] Berdasarkan dokumen laboratorium:\n" + "\n".join(lines)


def _llm_answer(question: str, hits: list[dict]) -> str:
    """Single seam for answer generation; swap backend here."""
    if config.OFFLINE or not config.GEMINI_API_KEY:
        return _offline_answer(question, hits)
    try:
        return _llm_gemini(question, hits)
    except Exception:
        return _offline_answer(question, hits)


def answer(question: str) -> dict:
    """Return {answer, sources, refused, latency_s} for a user question."""
    started = time.perf_counter()
    question = (question or "").strip()
    hits = _retrieve(question) if question else []
    if not hits:
        return {
            "answer": REFUSAL,
            "sources": [],
            "refused": True,
            "latency_s": round(time.perf_counter() - started, 4),
        }
    text = _llm_answer(question, hits)
    # The model signals "not in the corpus" with the exact phrase required by the prompt.
    if "tidak ditemukan" in text.lower():
        return {
            "answer": REFUSAL,
            "sources": [],
            "refused": True,
            "latency_s": round(time.perf_counter() - started, 4),
        }
    sources = [
        {
            "source": h["source"],
            "page": h["page"],
            "section": h["section"],
            "score": h["score"],
            "snippet": h["text"][:300],
        }
        for h in hits
    ]
    return {
        "answer": text,
        "sources": sources,
        "refused": False,
        "latency_s": round(time.perf_counter() - started, 4),
    }
