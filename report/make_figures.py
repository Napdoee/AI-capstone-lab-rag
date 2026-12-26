#!/usr/bin/env python3
"""Generate report figures: architecture diagram and latency chart."""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "report" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

INK = "#1f2933"
ACCENT = "#2563eb"
MUTED = "#64748b"
FILL_A = "#eef2ff"
FILL_B = "#ecfdf5"
FILL_C = "#fff7ed"


def box(ax, x, y, w, h, title, subtitle="", fill=FILL_A, edge=ACCENT):
    ax.add_patch(
        FancyBboxPatch(
            (x, y), w, h, boxstyle="round,pad=0.012,rounding_size=0.02",
            linewidth=1.6, edgecolor=edge, facecolor=fill, zorder=2,
        )
    )
    ax.text(x + w / 2, y + h * 0.62, title, ha="center", va="center", fontsize=10.5,
            fontweight="bold", color=INK, zorder=3)
    if subtitle:
        ax.text(x + w / 2, y + h * 0.3, subtitle, ha="center", va="center", fontsize=8.4,
                color=MUTED, zorder=3)


def arrow(ax, start, end, label="", color=ACCENT, rad=0.0):
    ax.add_patch(
        FancyArrowPatch(
            start, end, arrowstyle="-|>", mutation_scale=13, linewidth=1.5,
            color=color, connectionstyle=f"arc3,rad={rad}", zorder=1,
        )
    )
    if label:
        mx, my = (start[0] + end[0]) / 2, (start[1] + end[1]) / 2
        ax.text(mx, my + 0.03, label, ha="center", va="bottom", fontsize=8, color=MUTED)


def architecture() -> None:
    fig, ax = plt.subplots(figsize=(11, 6.4))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.text(0.02, 0.96, "Jalur ingestion (offline)", fontsize=11, fontweight="bold", color=INK)
    box(ax, 0.02, 0.70, 0.20, 0.16, "data/raw/*.md", "97 dokumen Markdown", FILL_B, "#059669")
    box(ax, 0.28, 0.70, 0.20, 0.16, "ingest.py", "heading + penanda halaman\n700 char / overlap 100", FILL_B, "#059669")
    box(ax, 0.54, 0.70, 0.20, 0.16, "Embedding lokal", "MiniLM multilingual\n384 dimensi (ONNX)", FILL_B, "#059669")
    box(ax, 0.80, 0.70, 0.18, 0.16, "ChromaDB", "koleksi lab_kb\n1.526 chunk, cosine", FILL_B, "#059669")
    arrow(ax, (0.22, 0.78), (0.28, 0.78))
    arrow(ax, (0.48, 0.78), (0.54, 0.78))
    arrow(ax, (0.74, 0.78), (0.80, 0.78))

    ax.text(0.02, 0.58, "Jalur query (online)", fontsize=11, fontweight="bold", color=INK)
    box(ax, 0.02, 0.28, 0.16, 0.18, "Pengguna", "Streamlit UI", FILL_A)
    box(ax, 0.22, 0.28, 0.16, 0.18, "Embed query", "vektor 384-d", FILL_A)
    box(ax, 0.42, 0.28, 0.18, 0.18, "Hybrid retrieval", "pool 50 -> rerank\n0,7 cos + 0,3 leksikal", FILL_A)
    box(ax, 0.64, 0.28, 0.14, 0.18, "Filter", "cos >= 0,35\natau lex >= 0,5\ntop-5", FILL_A)
    box(ax, 0.82, 0.28, 0.16, 0.18, "Gemini LLM", "gemini-3.5-flash-lite\ntemp 0,0 + prompt ketat", FILL_C, "#ea580c")
    box(ax, 0.42, 0.04, 0.36, 0.14, "Jawaban + sitasi", "langkah bernomor, nama berkas, halaman, skor", FILL_C, "#ea580c")
    box(ax, 0.80, 0.04, 0.18, 0.14, "Penolakan", "refused = true, tanpa sumber", "#fef2f2", "#dc2626")

    arrow(ax, (0.18, 0.37), (0.22, 0.37))
    arrow(ax, (0.38, 0.37), (0.42, 0.37))
    arrow(ax, (0.60, 0.37), (0.64, 0.37))
    arrow(ax, (0.78, 0.37), (0.82, 0.37))
    arrow(ax, (0.86, 0.70), (0.53, 0.46), "query vektor", MUTED, rad=-0.15)
    arrow(ax, (0.86, 0.28), (0.70, 0.18), "", "#ea580c")
    arrow(ax, (0.91, 0.28), (0.91, 0.18), "", "#dc2626")

    fig.savefig(OUT / "arsitektur.png", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def latency() -> None:
    rows = list(csv.DictReader((ROOT / "eval" / "results.csv").open(encoding="utf-8")))
    labels = [r["id"] for r in rows]
    values = [float(r["latency_s"]) for r in rows]
    colors = ["#2563eb" if r["refused"] == "False" else "#dc2626" for r in rows]

    fig, ax = plt.subplots(figsize=(10, 4))
    bars = ax.bar(labels, values, color=colors, width=0.68)
    ax.set_ylabel("Latensi (detik)")
    ax.set_xlabel("Skenario uji")
    ax.set_title("Latensi per skenario (biru = menjawab, merah = menolak)", fontsize=11)
    ax.grid(axis="y", linestyle=":", alpha=0.5)
    ax.set_axisbelow(True)
    for b, v in zip(bars, values):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.08, f"{v:.2f}", ha="center", fontsize=7.5)
    ax.set_ylim(0, max(values) + 0.8)
    fig.savefig(OUT / "latensi.png", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    architecture()
    latency()
    print("figures written:", *[p.name for p in sorted(OUT.glob("*.png"))])
