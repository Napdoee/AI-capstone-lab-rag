"""Run all eval scenarios through rag.answer and write eval/results.csv + eval/results.md.

Usage (offline): OFFLINE=1 python eval/run_eval.py
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import rag  # noqa: E402

EVAL_DIR = Path(__file__).resolve().parent
CATEGORY_LABEL = {
    "in_domain": "In-domain",
    "ambiguous": "Ambiguous",
    "out_of_domain": "Out-of-domain",
    "not_in_corpus": "Not in corpus",
}


def retrieval_hit(scenario: dict, result: dict) -> bool:
    """True if any expected keyword appears in the retrieved sources/snippets."""
    haystack = " ".join(
        f"{s['source']} {s['section']} {s['snippet']}" for s in result["sources"]
    ).lower()
    return any(kw.lower() in haystack for kw in scenario["expected_keywords"])


def main() -> None:
    scenarios = json.loads((EVAL_DIR / "scenarios.json").read_text(encoding="utf-8"))
    rows = []
    for i, sc in enumerate(scenarios, 1):
        res = rag.answer(sc["query"])
        hit = retrieval_hit(sc, res)
        refused = bool(res["refused"])
        ok_refusal = refused == bool(sc["expect_refusal"])
        top = res["sources"][0]["source"] if res["sources"] else "-"
        notes = []
        if not ok_refusal:
            notes.append("refusal tidak sesuai harapan")
        if not sc["expect_refusal"] and not hit:
            notes.append("kata kunci tidak ditemukan")
        if res["sources"]:
            notes.append(f"top: {top} ({res['sources'][0]['score']:.2f})")
        rows.append(
            {
                "no": i,
                "id": sc["id"],
                "query": sc["query"],
                "category": sc["category"],
                "expect_refusal": bool(sc["expect_refusal"]),
                "refused": refused,
                "retrieval_hit": hit,
                "latency_s": res["latency_s"],
                "answer_chars": len(res["answer"]),
                "n_sources": len(res["sources"]),
                "refusal_ok": ok_refusal,
                "notes": "; ".join(notes) if notes else "OK",
            }
        )

    with (EVAL_DIR / "results.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    n = len(rows)
    refusal_acc = sum(r["refusal_ok"] for r in rows) / n
    answered = [r for r in rows if not r["expect_refusal"]]
    hit_rate = sum(r["retrieval_hit"] for r in answered) / len(answered) if answered else 0.0
    avg_lat = sum(r["latency_s"] for r in rows) / n

    lines = [
        "# Hasil Evaluasi RAG Chatbot Laboratorium Komputer",
        "",
        f"Total skenario: {n} | Embedding mode: `{__import__('config').EMBED_MODE}` | "
        f"Threshold: `{__import__('config').SIM_THRESHOLD}` | Top-K: `{__import__('config').TOP_K}`",
        "",
        "| No | Skenario | Kategori | Diharapkan | Refused | Retrieval Hit | Latensi | Catatan |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        lines.append(
            f"| {r['no']} | {r['query']} | {CATEGORY_LABEL.get(r['category'], r['category'])} | "
            f"{'Menolak' if r['expect_refusal'] else 'Menjawab'} | "
            f"{'Ya' if r['refused'] else 'Tidak'} | {'Ya' if r['retrieval_hit'] else 'Tidak'} | "
            f"{r['latency_s']:.3f} s | {r['notes']} |"
        )
    lines += [
        "",
        "## Ringkasan",
        "",
        f"- Akurasi keputusan menolak (refusal accuracy): **{refusal_acc * 100:.1f}%** "
        f"({sum(r['refusal_ok'] for r in rows)}/{n})",
        f"- Retrieval hit rate (skenario yang harus dijawab): **{hit_rate * 100:.1f}%** "
        f"({sum(r['retrieval_hit'] for r in answered)}/{len(answered)})",
        f"- Rata-rata latensi: **{avg_lat * 1000:.1f} ms**",
        f"- Rata-rata jumlah sumber per jawaban: **{sum(r['n_sources'] for r in rows) / n:.2f}**",
        "",
    ]
    (EVAL_DIR / "results.md").write_text("\n".join(lines), encoding="utf-8")

    print(f"scenarios      : {n}")
    print(f"refusal acc    : {refusal_acc * 100:.1f}%")
    print(f"retrieval hit  : {hit_rate * 100:.1f}%")
    print(f"avg latency    : {avg_lat * 1000:.1f} ms")
    print(f"wrote          : {EVAL_DIR / 'results.csv'}, {EVAL_DIR / 'results.md'}")


if __name__ == "__main__":
    main()
