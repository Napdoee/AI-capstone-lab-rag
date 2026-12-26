# AGENTS.md

## Overview
RAG chatbot answering questions about the Computer Lab (Lab Komputer, Prodi Sistem Informasi UIN Alauddin Makassar) from a 97-document corpus: SOP, troubleshooting, FAQ, practicum modules. Every answer cites source file + page.
Stack: Python 3.12, Streamlit, ChromaDB (persistent, cosine), fastembed ONNX, google-genai (optional), python-dotenv, pytest.
Three embedding backends (`local` default, `gemini`, `hash`) and two answer backends (`gemini`, offline extractive): the pipeline runs offline with no API key.
Retrieval is hybrid: Chroma pool of 50, rerank `0.7*cosine + 0.3*lexical` (substring match), keep if `cosine >= SIM_THRESHOLD` or `lexical >= 0.5`.

```bash
python3.12 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
```

## Commands
```bash
python ingest.py                 # chunk + embed + write ./chroma_db and data/chunks.jsonl
python ingest.py --stats-only    # chunk + stats only, no embedding/Chroma write
streamlit run app.py             # chat UI on http://localhost:8501
python eval/run_eval.py          # 15 scenarios -> eval/results.csv, eval/results.md
pytest -q                        # pipeline tests (needs chroma_db from ingest)
```

## Conventions
```python
def answer(question: str) -> dict:
    """Return {answer, sources, refused, latency_s} for a user question."""
    hits = _retrieve(question)
    if not hits:
        return {"answer": REFUSAL, "sources": [], "refused": True, "latency_s": 0.0}
```

## Boundaries
- **NEVER** commit `.env`; it is git-ignored and stays local.
- **NEVER** hardcode API keys. Use env vars; `.env.example` shows `<YOUR_GEMINI_API_KEY>`.
- UI copy and refusal messages are Indonesian; code, comments, docs are English.
- Do not modify `/home/ubuntu/scripts/sin-lab-scraper/`; `data/raw/` is a copy.
- No invented lab rules: answers come only from retrieved context.

## Dependencies
- `streamlit` chat UI; `chromadb` persistent vector store (`./chroma_db`, collection `lab_kb`, cosine); `fastembed` local ONNX embeddings (multilingual MiniLM, no quota); `google-genai` Gemini generation + optional embeddings (lazy import); `python-dotenv` loads `.env`; `pytest` tests.

## Config
`GEMINI_API_KEY` (default empty) enables Gemini. `OFFLINE` (default `1` without key) forces hash embeddings + extractive answers. `LLM_MODEL` `gemini-3.5-flash-lite`, `EMBED_BACKEND` `local` (`local`|`gemini`|`hash`), `EMBED_MODEL` `gemini-embedding-001`, `LOCAL_EMBED_MODEL` `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, `TOP_K` 5, `SIM_THRESHOLD` 0.35, `LAB_APP_URL` Railway lab app URL.

## Error Handling
- Gemini generate retries with exponential backoff (3 attempts); embedding retries 5x with 45s wait on 429 and paces batches to ~90 items/min.
- If the Gemini answer call still fails, `rag.answer` falls back to the offline extractive answer.
- No chunk passing `cosine >= SIM_THRESHOLD` or `lexical >= 0.5` -> refusal message, no LLM call.
- LLM reply containing `tidak ditemukan` -> refusal message, `refused=True`, empty sources.
- Missing `chroma_db` -> run `python ingest.py`; ingest recreates the collection every run.

## Troubleshooting
- **Refuses every question offline**: DB built with another embedding mode; rerun `python ingest.py`.
- **Gemini 429/quota**: free tier `gemini-embedding-001` is 1000 embed requests/day (one per chunk) and 100/min; keep `EMBED_BACKEND=local`, or set `OFFLINE=1`.
- **Switched embedding backend, retrieval garbage**: re-ingest in the new mode; embeddings are not comparable across backends.
- **Model 404/403 on AI Studio key**: `gemini-2.5-flash` is retired for new users and `text-embedding-004` is denied; use `gemini-3.5-flash-lite` + `gemini-embedding-001`.
- **`chromadb` install fails on Python 3.14**: use `python3.12 -m venv .venv`.
- **Streamlit port busy**: `streamlit run app.py --server.port 8502`.
