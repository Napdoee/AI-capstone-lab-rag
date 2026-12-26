"""Ingest the lab corpus: parse markdown, chunk with metadata, embed, persist to ChromaDB.

Usage:
    python ingest.py                # full ingest
    python ingest.py --stats-only   # parse + chunk + stats, skip embedding/Chroma
"""
import argparse
import json
import re
import sys
from pathlib import Path

import config
from embeddings import embed_texts

MAX_CHARS = 700
OVERLAP = 100

_FRONT_MATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n?", re.S)
_PAGE_RE = re.compile(r"<!--\s*page\s+(\d+)\s*-->")
_HEADING_RE = re.compile(r"^(#{1,3})\s+(.+?)\s*$")
_SENTENCE_RE = re.compile(r"(?<=[.!?])\s+|\n+")


def parse_front_matter(raw: str) -> tuple[dict[str, str], str]:
    """Split YAML-ish front matter (key: value lines) from the body."""
    m = _FRONT_MATTER_RE.match(raw)
    if not m:
        return {}, raw
    meta: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            key, _, value = line.partition(":")
            meta[key.strip()] = value.strip().strip('"').strip("'")
    return meta, raw[m.end() :]


def chunk_text(text: str, max_chars: int = MAX_CHARS, overlap: int = OVERLAP) -> list[str]:
    """Split text into <= max_chars chunks on word boundaries with ~overlap chars of overlap."""
    words = text.split()
    chunks: list[str] = []
    cur: list[str] = []
    i = 0
    while i < len(words):
        w = words[i]
        if len(w) > max_chars:  # pathological token (URL, base64): hard split
            if cur:
                chunks.append(" ".join(cur))
                cur = []
            chunks.append(w[:max_chars])
            words[i] = w[max_chars:]
            continue
        if cur and len(" ".join(cur)) + 1 + len(w) > max_chars:
            chunks.append(" ".join(cur))
            ov: list[str] = []
            if len(cur) > 1:
                for w2 in reversed(cur):
                    if len(" ".join([w2] + ov)) > overlap:
                        break
                    ov.insert(0, w2)
                while ov and len(" ".join(ov + [w])) > max_chars:
                    ov.pop(0)
            cur = ov
            if cur and len(" ".join(cur + [w])) > max_chars:
                cur = []
            continue  # retry w with the fresh/overlapped buffer
        cur.append(w)
        i += 1
    if cur:
        chunks.append(" ".join(cur))
    return chunks


def _blocks(raw_body: str, title: str) -> list[tuple[str, int | None, str]]:
    """Split body into (section_path, page, text) blocks by headings and page markers."""
    blocks: list[tuple[str, int | None, str]] = []
    headings: list[tuple[int, str]] = []  # (level, text) stack
    page: int | None = None
    buf: list[str] = []

    def flush() -> None:
        text = " ".join(" ".join(buf).split())
        if text:
            section = " > ".join(h for _, h in headings) or title
            blocks.append((section, page, text))
        buf.clear()

    for line in raw_body.splitlines():
        pm = _PAGE_RE.search(line)
        if pm:
            flush()
            page = int(pm.group(1))
            line = _PAGE_RE.sub("", line)
            if not line.strip():
                continue
        hm = _HEADING_RE.match(line.strip())
        if hm:
            flush()
            level, text = len(hm.group(1)), hm.group(2).strip()
            if level == 1:
                headings = [(1, text)]  # H1 is the document root, not a section
            else:
                while headings and headings[-1][0] >= level:
                    headings.pop()
                if not headings:
                    headings = [(1, title)]
                headings.append((level, text))
            continue
        buf.append(line)
    flush()
    return blocks


def parse_doc(path: Path) -> list[dict]:
    """Parse one markdown file into chunk dicts (without ids)."""
    meta, body = parse_front_matter(path.read_text(encoding="utf-8", errors="replace"))
    title = meta.get("title") or path.stem
    doc_type = meta.get("type", "unknown")
    chunks: list[dict] = []
    for section, page, text in _blocks(body, title):
        # Lead with the leaf heading so the chunk carries its own topic.
        leaf = section.split(" > ")[-1]
        prefix = leaf if leaf and not text.startswith(leaf) else ""
        for part in chunk_text(f"{prefix}\n{text}" if prefix else text):
            chunks.append(
                {
                    "source": path.name,
                    "title": title,
                    "type": doc_type,
                    "page": page,
                    "section": section,
                    "text": part,
                }
            )
    return chunks


def build_chunks() -> tuple[list[dict], int]:
    """Chunk every data/raw/*.md; returns (chunks with ids, number of docs)."""
    files = sorted(config.DATA_DIR.glob("*.md"))
    all_chunks: list[dict] = []
    for path in files:
        for i, chunk in enumerate(parse_doc(path)):
            all_chunks.append({"id": f"{path.stem}-{i}", **chunk})
    return all_chunks, len(files)


def _meta_for_chroma(chunk: dict) -> dict:
    return {
        "source": chunk["source"],
        "title": chunk["title"],
        "type": chunk["type"],
        "page": chunk["page"] if chunk["page"] is not None else -1,
        "section": chunk["section"],
    }


def ingest(chunks: list[dict]) -> None:
    import chromadb

    client = chromadb.PersistentClient(path=str(config.CHROMA_DIR))
    try:
        client.delete_collection(config.COLLECTION_NAME)
    except Exception:
        pass  # collection did not exist yet
    col = client.create_collection(
        name=config.COLLECTION_NAME, metadata={"hnsw:space": "cosine"}
    )
    batch_size = 100
    for start in range(0, len(chunks), batch_size):
        batch = chunks[start : start + batch_size]
        # Embed the title + section too: contextual headers improve lexical matching.
        inputs = [f"{c['title']}. {c['section']}. {c['text']}" for c in batch]
        vectors = embed_texts(inputs)
        col.add(
            ids=[c["id"] for c in batch],
            documents=[c["text"] for c in batch],
            metadatas=[_meta_for_chroma(c) for c in batch],
            embeddings=vectors,
        )
        print(f"  embedded {min(start + batch_size, len(chunks))}/{len(chunks)}", end="\r")
    print()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stats-only", action="store_true", help="skip embedding and Chroma write")
    args = parser.parse_args()

    if not config.DATA_DIR.exists():
        sys.exit(f"Corpus not found: {config.DATA_DIR}")

    chunks, n_docs = build_chunks()
    config.CHUNKS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with config.CHUNKS_PATH.open("w", encoding="utf-8") as fh:
        for chunk in chunks:
            fh.write(json.dumps(chunk, ensure_ascii=False) + "\n")

    sizes = [len(c["text"]) for c in chunks]
    avg = sum(sizes) / len(sizes) if sizes else 0
    print(f"documents : {n_docs}")
    print(f"chunks    : {len(chunks)}")
    print(f"avg chars : {avg:.1f} (max {max(sizes) if sizes else 0})")
    print(f"embed mode: {config.EMBED_MODE}")
    print(f"chunks out: {config.CHUNKS_PATH}")

    if args.stats_only:
        print("--stats-only: skipped embedding and Chroma write")
        return
    ingest(chunks)
    print(f"chroma db : {config.CHROMA_DIR} (collection '{config.COLLECTION_NAME}', cosine)")


if __name__ == "__main__":
    main()
