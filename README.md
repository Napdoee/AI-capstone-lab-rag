# Lab Computer RAG Chatbot

Retrieval-Augmented Generation (RAG) chatbot for the Computer Laboratory of the Information Systems
Study Program, UIN Alauddin Makassar (capstone project, *Kecerdasan Buatan*). It answers questions
about lab SOPs, operating hours, damage reports, troubleshooting, and practicum modules, and it
**always cites the source file and page** used for the answer.

## Problem

Lab rules and troubleshooting knowledge are spread across SOP documents, FAQ entries, scraped
campus pages, and dozens of Moodle practicum modules (PDF). Students keep asking the same questions
in chat, and assistants repeat the same answers. A plain chatbot would hallucinate lab rules; this
project restricts every answer to retrieved passages and refuses when the corpus does not contain
the answer.

## Architecture

```mermaid
flowchart LR
    A[data/raw/*.md<br/>97 documents] --> B[ingest.py<br/>front matter + heading + page split]
    B --> C[chunk_text<br/><=700 chars, 100 overlap]
    C --> D[embeddings.py<br/>local fastembed | gemini | hash]
    D --> E[(ChromaDB<br/>./chroma_db, cosine)]
    C --> F[data/chunks.jsonl]
    Q[User question] --> G[Streamlit app.py]
    G --> H[rag.answer]
    H --> D
    H --> E
    E --> I{hybrid rerank<br/>score >= threshold or lex >= 0.5?}
    I -- no --> J[Refusal message]
    I -- yes --> K[_llm_answer<br/>Gemini temp 0 or offline extractive]
    K --> L[Answer + sources + latency]
    L --> G
```

Pipeline: question -> embedding -> Chroma pool (50 chunks) -> hybrid rerank
(`0.7 * cosine + 0.3 * lexical overlap`, lexical = share of question words found as substrings so
`pinjam` matches `peminjaman`) -> keep chunks with `cosine >= SIM_THRESHOLD` or `lexical >= 0.5` ->
top-K -> prompt with Indonesian system rules -> answer with citations. When the model replies with
the exact phrase `tidak ditemukan dalam dokumen`, `rag.answer` returns the refusal message with no
sources. The LLM call sits behind `rag._llm_answer`, so the backend can be swapped without touching
retrieval.

## Dataset

97 Markdown documents in `data/raw/` (copy of the `sin-lab-scraper` corpus; originals untouched):

| Type | Docs | Origin |
|---|---|---|
| `modul` | 80 | Moodle practicum modules (PDF converted to Markdown, `<!-- page N -->` markers) |
| `sop` | 2 | Written lab SOP: borrowing/return, lab usage |
| `troubleshooting` | 4 | Written guides: projector, PC, network, software |
| `faq` | 1 | Written lab FAQ |
| `reference` | 1 | Lab equipment list and practicum schedule |
| `pages`, `posts` | 9 | Campus site scrape (prodi profile, curriculum, facilities, etc.) |

Each file has YAML front matter (`source`, `type`, `title`, optional `pages`) and Markdown headings;
PDF-derived files also contain `<!-- page N -->` markers.

### Chunking strategy

1. Strip YAML front matter; keep `title` and `type`.
2. Split the body by `##`/`###` headings into sections with a heading path (`H1 > H2 > H3`).
3. Inside a section, split at `<!-- page N -->` markers so each chunk carries its page number.
4. Prefix each chunk with its leaf heading, then split into chunks of **max 700 characters** with
   **100 characters of overlap** on word boundaries (never mid-word; pathologically long tokens are
   hard-split).
5. Metadata per chunk: `source` (file name), `title`, `type`, `page` (int or null), `section`.
   IDs are `<file-stem>-<index>`. Stored in ChromaDB (`./chroma_db`, collection `lab_kb`, cosine) and
   in `data/chunks.jsonl`. The collection is deleted and recreated on every ingest run.

Current corpus: **97 documents, 1526 chunks, 472 chars average (max 700)**.

## How to run

```bash
cd /home/ubuntu/scripts/ai-capstone-lab-rag
python3.12 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env          # leave GEMINI_API_KEY empty for offline mode
python ingest.py              # parse, chunk, embed, write chroma_db + data/chunks.jsonl
streamlit run app.py          # http://localhost:8501
```

`python ingest.py --stats-only` prints chunk stats without embedding or writing ChromaDB.
If `chroma_db` is missing, run `python ingest.py` first.

## How to run eval

```bash
OFFLINE=1 python eval/run_eval.py
pytest -q
```

`eval/scenarios.json` holds 15 scenarios (8 in-domain, 3 ambiguous, 2 out-of-domain, 2 not-in-corpus).
The runner writes `eval/results.csv` and `eval/results.md` (table + summary: average latency,
refusal accuracy, retrieval hit rate). Offline result on this corpus: refusal accuracy 15/15,
retrieval hit 11/11, average latency ~54 ms (first query includes Chroma load). With the local
embedding model + Gemini `gemini-3.5-flash-lite` answers: refusal accuracy 15/15, retrieval hit 11/11,
average latency ~2.5 s.

## Embedding backends and Gemini

`EMBED_BACKEND` picks the vector backend; changing it **requires re-ingesting** (vectors from
different backends are not comparable).

| Backend | What | Notes |
|---|---|---|
| `local` (default) | fastembed ONNX, `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, 384-dim | No API quota, ~2 min for 1526 chunks on CPU |
| `gemini` | `gemini-embedding-001` via google-genai | Free tier is **1000 embed requests/day** and each chunk counts as one request, so a 1526-chunk corpus cannot be embedded in one day on the free tier; batches of 50 paced at ~90 items/min |
| `hash` | 384-dim hashed bag-of-words | Offline fallback, lexical only |

Generation uses `LLM_MODEL` (default `gemini-3.5-flash-lite`) at temperature 0.0 with 3 attempts and
exponential backoff; if it still fails, the offline extractive answer is used as fallback (prefixed
`[mode offline]`). Model availability on AI Studio keys as of Dec 2026: `gemini-2.5-flash` returns
404 ("no longer available to new users"), `text-embedding-004` returns 403 — use
`gemini-3.5-flash-lite` and `gemini-embedding-001`.

## Offline mode

Without a key (`OFFLINE=1`, default when the key is empty) the pipeline is fully runnable:

- **Embeddings**: `hash` backend — deterministic 384-dim bag-of-words feature hashing (lowercased
  tokens, Indonesian/English stopwords removed, sublinear tf, blake2b bucket assignment), L2-normalized.
- **Answers**: extractive — the 2-3 highest-scoring context sentences with inline citations,
  prefixed `[mode offline] `.

## Configuration

| Env var | Default | Meaning |
|---|---|---|
| `GEMINI_API_KEY` | empty | Enables Gemini backends when set |
| `OFFLINE` | `1` if no key, else `0` | Force hash embeddings + extractive answers |
| `LLM_MODEL` | `gemini-3.5-flash-lite` | Generation model |
| `EMBED_BACKEND` | `local` | `local` \| `gemini` \| `hash` |
| `EMBED_MODEL` | `gemini-embedding-001` | Embedding model when `EMBED_BACKEND=gemini` |
| `LOCAL_EMBED_MODEL` | `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` | fastembed model |
| `TOP_K` | `5` | Chunks retrieved per question |
| `SIM_THRESHOLD` | `0.35` | Minimum cosine similarity kept |
| `LAB_APP_URL` | Railway lab app URL | "Ajukan peminjaman alat" link |

## Project layout

```
config.py        env-driven settings
embeddings.py    embed_texts(): local | gemini | hash backends
ingest.py        parse -> chunk -> embed -> ChromaDB + data/chunks.jsonl
rag.py           answer(): hybrid retrieve -> LLM/extractive -> refusal check -> sources
app.py           Streamlit chat UI (Indonesian)
eval/            scenarios.json, run_eval.py, results.csv, results.md
tests/           test_pipeline.py (pytest)
data/raw/        97 Markdown documents
AGENTS.md        CLAUDE.md (same content, agent instructions)
```

## Limitations

- **Threshold calibration**: the 0.35 cosine threshold was tuned on the `local` model. The `hash`
  backend is lexical only: paraphrases may be refused, and questions that reuse lab vocabulary
  (e.g. "harga bitcoin hari ini" — "harga" occurs in OOP modules) can pass the threshold. Re-check
  `eval/results.md` after changing `EMBED_BACKEND`.
- **Refusal depends on the LLM** for borderline questions: retrieval passes weak matches and the model
  decides. The refusal flag is derived from the required phrase `tidak ditemukan dalam dokumen`.
- **Offline answers are extractive**, not generative: they quote 2-3 sentences and may miss
  conditions or step ordering; they never paraphrase.
- **Page numbers are only available** for documents that contain `<!-- page N -->` markers (the 80
  Moodle modules). SOP/FAQ/troubleshooting chunks have `page: null`.
- **Scraped campus pages** are noisy and occasionally win retrieval for generic "laboratorium" queries.
- **No conversation memory**: each question is answered independently; the Streamlit history is
  display-only.
- **No authentication/rate limiting**; this is a demo for campus lab use, not a production service.
- **Re-ingest after changing embedding mode**; mixed vectors silently degrade retrieval.
