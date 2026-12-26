"""Central configuration. Reads environment variables (and .env via python-dotenv)."""
import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
if not GEMINI_API_KEY:
    try:  # Streamlit Cloud exposes secrets via st.secrets, not as env vars
        import streamlit as st

        GEMINI_API_KEY = str(st.secrets.get("GEMINI_API_KEY", "")).strip()
    except Exception:
        pass
LLM_MODEL = os.getenv("LLM_MODEL", "gemini-3.5-flash-lite").strip()
EMBED_MODEL = os.getenv("EMBED_MODEL", "gemini-embedding-001").strip()

# Offline by default when there is no key; an explicit OFFLINE env var wins.
_offline_env = os.getenv("OFFLINE")
OFFLINE = (not GEMINI_API_KEY) if _offline_env is None else _offline_env.strip().lower() in ("1", "true", "yes")

LOCAL_EMBED_MODEL = os.getenv(
    "LOCAL_EMBED_MODEL", "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
).strip()
EMBED_BACKEND = os.getenv("EMBED_BACKEND", "local").strip().lower()

TOP_K = int(os.getenv("TOP_K", "5"))
SIM_THRESHOLD = float(os.getenv("SIM_THRESHOLD", "0.35"))
LAB_APP_URL = os.getenv("LAB_APP_URL", "https://frontend-production-2b3f255f.up.railway.app").strip()

DATA_DIR = ROOT / "data" / "raw"
CHUNKS_PATH = ROOT / "data" / "chunks.jsonl"
CHROMA_DIR = ROOT / "chroma_db"
COLLECTION_NAME = "lab_kb"
# hash = offline lexical fallback; local = fastembed ONNX (no quota); gemini = API (1000 req/day free)
if OFFLINE:
    EMBED_MODE = "hash"
elif EMBED_BACKEND == "gemini" and not GEMINI_API_KEY:
    EMBED_MODE = "hash"
else:
    EMBED_MODE = EMBED_BACKEND
