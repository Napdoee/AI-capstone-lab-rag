"""Streamlit chat UI for the Lab Computer RAG chatbot (Indonesian UI copy)."""
import json
from pathlib import Path

import streamlit as st

import config

ROOT = Path(__file__).resolve().parent


@st.cache_resource
def get_retriever():
    """Load the RAG pipeline once per Streamlit session/process."""
    import rag

    return rag.answer


@st.cache_data
def kb_stats() -> dict:
    """KB stats read from data/chunks.jsonl (written by ingest.py)."""
    if not config.CHUNKS_PATH.exists():
        return {"documents": 0, "chunks": 0}
    docs, chunks = set(), 0
    with config.CHUNKS_PATH.open(encoding="utf-8") as fh:
        for line in fh:
            row = json.loads(line)
            docs.add(row["source"])
            chunks += 1
    return {"documents": len(docs), "chunks": chunks}


st.set_page_config(page_title="Asisten Laboratorium Komputer", layout="centered")

answer_fn = get_retriever()

# Build the vector store on first use when the deployed app ships without chroma_db.
import rag  # noqa: E402

with st.spinner("Menyiapkan basis pengetahuan..."):
    rag._get_collection()

stats = kb_stats()

with st.sidebar:
    st.header("Basis Pengetahuan")
    st.metric("Dokumen", stats["documents"])
    st.metric("Potongan teks (chunk)", stats["chunks"])
    st.write(f"Mode embedding: `{config.EMBED_MODE}`")
    st.write(f"Ambang kemiripan: `{config.SIM_THRESHOLD}`")
    st.write(f"Top-K: `{config.TOP_K}`")
    st.divider()
    st.link_button("Ajukan peminjaman alat", config.LAB_APP_URL, use_container_width=True)
    if st.button("Bersihkan percakapan", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

st.title("Asisten Laboratorium Komputer")
st.caption(
    "Tanya SOP peminjaman, jam operasional, troubleshooting, atau modul praktikum. "
    "Setiap jawaban menyertakan sumber dokumen."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg["role"] == "assistant" and msg.get("sources"):
            with st.expander(f"Sumber ({len(msg['sources'])})"):
                for src in msg["sources"]:
                    page = f"hal. {src['page']}" if src["page"] else "tanpa halaman"
                    st.markdown(
                        f"**{src['source']}** — {page} · {src['section']} · "
                        f"skor {src['score']:.3f}"
                    )
                    st.caption(src["snippet"])
        if msg["role"] == "assistant" and msg.get("latency_s") is not None:
            st.caption(f"Latensi: {msg['latency_s'] * 1000:.1f} ms")

question = st.chat_input("Tulis pertanyaan Anda tentang laboratorium...")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)
    with st.chat_message("assistant"):
        with st.spinner("Mencari di dokumen laboratorium..."):
            result = answer_fn(question)
        st.markdown(result["answer"])
        if result["sources"]:
            with st.expander(f"Sumber ({len(result['sources'])})"):
                for src in result["sources"]:
                    page = f"hal. {src['page']}" if src["page"] else "tanpa halaman"
                    st.markdown(
                        f"**{src['source']}** — {page} · {src['section']} · "
                        f"skor {src['score']:.3f}"
                    )
                    st.caption(src["snippet"])
        st.caption(f"Latensi: {result['latency_s'] * 1000:.1f} ms")
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": result["answer"],
            "sources": result["sources"],
            "latency_s": result["latency_s"],
        }
    )
