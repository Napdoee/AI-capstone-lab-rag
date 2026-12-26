"""Minimal pipeline tests. Requires data/raw and chroma_db (run `python ingest.py` first)."""
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import pytest  # noqa: E402

import config  # noqa: E402
import ingest  # noqa: E402
import rag  # noqa: E402
from embeddings import embed_texts, embed_hash  # noqa: E402


@pytest.fixture(autouse=True)
def force_offline_answers(monkeypatch):
    """Answers use the deterministic extractive backend; embeddings stay as indexed."""
    monkeypatch.setattr(config, "OFFLINE", True)


def test_chunker_respects_max_size():
    text = " ".join(f"kata{i}" for i in range(600))
    chunks = ingest.chunk_text(text, max_chars=700, overlap=100)
    assert len(chunks) > 1
    assert all(len(c) <= 700 for c in chunks)
    assert all(not c.startswith(" ") and not c.endswith(" ") for c in chunks)


def test_chunker_keeps_long_token_bounded():
    chunks = ingest.chunk_text("awal " + "x" * 1500 + " akhir", max_chars=700, overlap=100)
    assert all(len(c) <= 700 for c in chunks)


def test_every_chunk_has_metadata():
    chunks, n_docs = ingest.build_chunks()
    assert n_docs == 97
    assert len(chunks) > 1000
    for c in chunks:
        assert c["id"] and c["source"].endswith(".md")
        assert c["title"] and c["type"] and c["section"] and c["text"]
        assert c["page"] is None or isinstance(c["page"], int)
        assert len(c["text"]) <= ingest.MAX_CHARS


def test_chunks_jsonl_matches_build():
    chunks, _ = ingest.build_chunks()
    on_disk = [json.loads(line) for line in config.CHUNKS_PATH.read_text(encoding="utf-8").splitlines()]
    assert len(on_disk) == len(chunks)


def test_offline_embedding_deterministic_and_unit_length():
    a = embed_texts(["Panduan troubleshooting proyektor"])
    b = embed_texts(["Panduan troubleshooting proyektor"])
    assert a == b
    assert len(a[0]) == 384
    assert math.isclose(math.sqrt(sum(v * v for v in a[0])), 1.0, rel_tol=1e-9)
    assert embed_hash("yang dan di") == embed_hash("yang dan di")  # stopword-only text


def test_retrieval_in_domain_returns_sources():
    res = rag.answer("Bagaimana prosedur peminjaman alat laboratorium?")
    assert res["refused"] is False
    assert len(res["sources"]) >= 1
    assert any(("peminjaman" in s["source"] or "faq" in s["source"]) for s in res["sources"])
    assert res["sources"][0]["score"] >= config.SIM_THRESHOLD


def test_out_of_domain_refused():
    res = rag.answer("resep rendang padang")
    assert res["refused"] is True
    assert res["sources"] == []
    assert "tidak ditemukan" in res["answer"]
