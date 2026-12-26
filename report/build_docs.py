#!/usr/bin/env python3
"""Build laporan.docx (from report/laporan.md) and slide demo.pptx."""

from __future__ import annotations

import re
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt, RGBColor
from pptx import Presentation
from pptx.dml.color import RGBColor as PRGB
from pptx.util import Inches as PIn, Pt as PPt

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT / "report" / "laporan.md"
DOCX = ROOT / "report" / "Laporan_Capstone_Chatbot_RAG_LabKomputer.docx"
PPTX = ROOT / "report" / "Slide_Demo_Chatbot_RAG_LabKomputer.pptx"

FONT = "Times New Roman"
BODY_PT = 12


# ---------------------------------------------------------------- markdown parse
def parse_blocks(text: str) -> list[tuple[str, object]]:
    blocks: list[tuple[str, object]] = []
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip():
            i += 1
            continue
        if line.startswith("```"):
            code: list[str] = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                code.append(lines[i])
                i += 1
            blocks.append(("code", code))
        elif line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s\-:|]+\|$", lines[i + 1].strip()):
            rows: list[list[str]] = []
            header = [c.strip() for c in line.strip("|").split("|")]
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            blocks.append(("table", (header, rows)))
        elif line.startswith("[[PAGEBREAK]]"):
            blocks.append(("pagebreak", None))
            i += 1
        elif line.startswith("[[IMAGE:"):
            spec = line[len("[[IMAGE:"):].rstrip("]]")
            path, _, caption = spec.partition("|")
            blocks.append(("image", (path, caption)))
            i += 1
        elif line.startswith("### "):
            blocks.append(("h3", line[4:]))
            i += 1
        elif line.startswith("## "):
            blocks.append(("h2", line[3:]))
            i += 1
        elif line.startswith("# "):
            blocks.append(("h1", line[2:]))
            i += 1
        elif line.startswith("- "):
            blocks.append(("bullet", line[2:]))
            i += 1
        else:
            blocks.append(("para", line))
            i += 1
    return blocks


def add_runs(par, text: str, size: int = BODY_PT, bold_all: bool = False) -> None:
    """Render **bold** and `code` inline spans."""
    for part in re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            run = par.add_run(part[2:-2])
            run.bold = True
        elif part.startswith("`") and part.endswith("`"):
            run = par.add_run(part[1:-1])
            run.font.name = "Consolas"
            run.font.size = Pt(size - 1)
        else:
            run = par.add_run(part)
            run.bold = bold_all
        run.font.name = FONT
        if run.font.size is None:
            run.font.size = Pt(size)


def style_doc(doc: Document) -> None:
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    sec.left_margin, sec.right_margin = Cm(3.0), Cm(2.5)
    sec.top_margin, sec.bottom_margin = Cm(2.5), Cm(2.5)
    normal = doc.styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(BODY_PT)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    pf = normal.paragraph_format
    pf.line_spacing = 1.5
    pf.space_after = Pt(6)


def build_docx() -> None:
    blocks = parse_blocks(MD.read_text(encoding="utf-8"))
    doc = Document()
    style_doc(doc)
    first_pagebreak = next(i for i, b in enumerate(blocks) if b[0] == "pagebreak")
    in_cover = True

    for index, (kind, value) in enumerate(blocks):
        if kind == "pagebreak":
            doc.add_page_break()
            in_cover = False
            continue
        if kind == "h1":
            par = doc.add_paragraph()
            par.alignment = WD_ALIGN_PARAGRAPH.CENTER if in_cover else WD_ALIGN_PARAGRAPH.LEFT
            par.paragraph_format.space_before = Pt(0 if in_cover else 12)
            par.paragraph_format.space_after = Pt(10)
            add_runs(par, value, size=14, bold_all=True)
        elif kind == "h2":
            par = doc.add_paragraph()
            par.alignment = WD_ALIGN_PARAGRAPH.LEFT
            par.paragraph_format.space_before = Pt(10)
            add_runs(par, value, size=12, bold_all=True)
        elif kind == "h3":
            par = doc.add_paragraph()
            add_runs(par, value, size=12, bold_all=True)
        elif kind == "para":
            par = doc.add_paragraph()
            par.alignment = WD_ALIGN_PARAGRAPH.CENTER if in_cover else WD_ALIGN_PARAGRAPH.JUSTIFY
            if in_cover:
                par.paragraph_format.line_spacing = 1.15
                par.paragraph_format.space_after = Pt(4)
            add_runs(par, value, bold_all=(in_cover and value.startswith("PROGRAM STUDI")))
        elif kind == "bullet":
            par = doc.add_paragraph(style="List Bullet")
            par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            add_runs(par, value)
        elif kind == "code":
            for code_line in value:
                par = doc.add_paragraph()
                par.paragraph_format.line_spacing = 1.0
                par.paragraph_format.space_after = Pt(0)
                par.paragraph_format.left_indent = Cm(0.8)
                run = par.add_run(code_line)
                run.font.name = "Consolas"
                run.font.size = Pt(9.5)
        elif kind == "table":
            header, rows = value
            table = doc.add_table(rows=1, cols=len(header))
            table.style = "Table Grid"
            table.alignment = WD_TABLE_ALIGNMENT.CENTER
            for cell, text in zip(table.rows[0].cells, header):
                cell.text = ""
                par = cell.paragraphs[0]
                par.paragraph_format.line_spacing = 1.0
                add_runs(par, text, size=10, bold_all=True)
            for row in rows:
                cells = table.add_row().cells
                for cell, text in zip(cells, row):
                    cell.text = ""
                    par = cell.paragraphs[0]
                    par.paragraph_format.line_spacing = 1.0
                    add_runs(par, text, size=10)
            doc.add_paragraph().paragraph_format.space_after = Pt(2)
        elif kind == "image":
            rel_path, caption = value
            par = doc.add_paragraph()
            par.alignment = WD_ALIGN_PARAGRAPH.CENTER
            par.add_run().add_picture(str(ROOT / rel_path), width=Inches(5.9))
            cap = doc.add_paragraph()
            cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = cap.add_run(caption)
            run.italic = True
            run.font.size = Pt(10)
            run.font.name = FONT

    # Page numbers in footer
    footer = doc.sections[0].footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer.add_run()
    fld = run._r.makeelement(qn("w:fldSimple"), {qn("w:instr"): "PAGE"})
    run._r.append(fld)

    doc.save(DOCX)
    print("docx:", DOCX, f"{DOCX.stat().st_size/1024:.0f} KB")


# ---------------------------------------------------------------- slides
SLIDES: list[dict] = [
    {
        "title": "Chatbot RAG Layanan Laboratorium Komputer",
        "subtitle": "Capstone Project Kecerdasan Buatan (MK55) — Prodi Sistem Informasi, UIN Alauddin Makassar",
        "bullets": ["<Nama Anggota 1> — <NIM 1>", "<Nama Anggota 2> — <NIM 2>", "Semester Ganjil 2026/2027"],
        "notes": "Perkenalkan tim dan satu kalimat inti: chatbot yang menjawab pertanyaan layanan laboratorium hanya dari dokumen resmi, lengkap dengan sitasi.",
    },
    {
        "title": "Masalah",
        "bullets": [
            "Informasi laboratorium tersebar di 5 kanal: SOP, troubleshooting, FAQ, modul Moodle, situs prodi",
            "Pertanyaan rutin berulang ke asisten: peminjaman alat, jam operasional, proyektor tanpa sinyal",
            "FAQ statis gagal menangani kalimat bebas, sinonim, dan singkatan",
            "Jawaban manual tidak konsisten dan sulit diaudit",
        ],
        "notes": "Tekankan beban pertanyaan berulang dan risiko jawaban tidak konsisten.",
    },
    {
        "title": "Solusi: Chatbot RAG",
        "bullets": [
            "Retrieval-Augmented Generation: ambil konteks dulu, baru model menyusun jawaban",
            "Jawaban hanya dari korpus, wajib sitasi berkas + halaman",
            "Menolak eksplisit bila informasi tidak ada di dokumen",
            "Basis pengetahuan bisa diperbarui cukup dengan menambah dokumen",
        ],
        "notes": "Bandingkan dengan LLM tanpa RAG yang bisa berhalusinasi.",
    },
    {
        "title": "Dataset dan Chunking",
        "bullets": [
            "97 dokumen: 80 modul praktikum, 2 SOP, 4 troubleshooting, 1 FAQ, 1 daftar alat, 9 halaman situs",
            "Sumber: Moodle prac.labsi.web.id (PDF ke Markdown) dan sin.fst.uin-alauddin.ac.id",
            "Chunk maksimal 700 karakter, tumpang tindih 100 karakter, batas kata",
            "Metadata: source, title, type, page, section",
            "Hasil: 1.526 chunk, rata-rata 472 karakter",
        ],
        "notes": "Sebutkan penanda halaman dari PDF ikut terbawa sehingga sitasi bisa per halaman.",
    },
    {
        "title": "Arsitektur Sistem",
        "image": "report/figures/arsitektur.png",
        "bullets": [],
        "notes": "Jelaskan dua jalur: ingestion offline dan query online.",
    },
    {
        "title": "Embedding dan Vector Database",
        "bullets": [
            "Embedding lokal: paraphrase-multilingual-MiniLM-L12-v2, 384 dimensi, ONNX",
            "Tanpa kuota API; 1.526 chunk terindeks ±2 menit di CPU",
            "ChromaDB persisten, metrik kosinus, koleksi lab_kb",
            "Backend alternatif: Gemini embedding dan hash offline (wajib re-ingest saat ganti)",
        ],
        "notes": "Alasan memilih embedding lokal: kuota gratis Gemini embedding 1000 request per hari, sedangkan satu chunk sama dengan satu request.",
    },
    {
        "title": "Retrieval Hybrid",
        "bullets": [
            "Ambil 50 kandidat dari kemiripan kosinus",
            "Peringkat ulang: 0,7 x kosinus + 0,3 x tumpang tindih leksikal (substring)",
            "Substring menangkap imbuhan: pinjam -> peminjaman",
            "Filter: kosinus >= 0,35 atau leksikal >= 0,5, lalu ambil top-5",
        ],
        "notes": "Tunjukkan contoh kenapa embedding saja tidak cukup untuk istilah teknis berimbuhan Indonesia.",
    },
    {
        "title": "Prompt Anti-Halusinasi",
        "bullets": [
            "7 aturan sistem: hanya dari konteks, sitasi setiap klaim, langkah bernomor",
            "Temperature 0,0; 3 percobaan dengan backoff eksponensial",
            "Frasa baku 'tidak ditemukan dalam dokumen' memicu penolakan resmi tanpa sumber",
            "Pertanyaan ambigu dijawab dengan asumsi, bukan ditolak",
        ],
        "notes": "Jelaskan mengapa penolakan diputuskan model untuk kasus batas, sementara ambang retrieval menangani kasus jelas.",
    },
    {
        "title": "Demo Aplikasi",
        "image": "report/figures/ui.png",
        "bullets": [
            "Streamlit: sidebar statistik basis pengetahuan, chat, panel Sumber",
            "Tombol Ajukan peminjaman alat ke aplikasi laboratorium",
        ],
        "notes": "Demo langsung: tanya proyektor tanpa sinyal, lalu tanya di luar topik untuk menunjukkan penolakan.",
    },
    {
        "title": "Hasil Evaluasi",
        "bullets": [
            "15 skenario: 8 in-domain, 3 ambigu, 2 out-of-domain, 2 di luar korpus",
            "Akurasi keputusan menolak 15/15 (100%)",
            "Retrieval hit 11/11 (100%)",
            "Rata-rata latensi 2,45 detik; rata-rata 3,67 sumber per jawaban",
            "7 pengujian otomatis (pytest) lulus semua",
        ],
        "notes": "Sebutkan latensi mode offline sekitar 54 ms untuk menunjukkan waktu didominasi panggilan LLM.",
    },
    {
        "title": "Etika AI dan Nilai Keislaman",
        "bullets": [
            "API key di .env, diabaikan Git; tidak ada kredensial di kode atau dokumen",
            "Korpus tanpa data pribadi; sumber dokumen internal dan halaman publik",
            "Mitigasi halusinasi: konteks terbatas, sitasi wajib, penolakan eksplisit",
            "Amanah menjaga data, tabayyun lewat verifikasi sumber, kemaslahatan layanan",
        ],
        "notes": "Hubungkan tabayyun dengan sitasi yang bisa diperiksa pengguna.",
    },
    {
        "title": "Keterbatasan dan Rencana",
        "bullets": [
            "Penolakan kasus batas bergantung pada model bahasa",
            "Nomor halaman hanya untuk modul praktikum",
            "Belum ada memori percakapan, autentikasi, atau pembatasan laju",
            "Rencana: cross-encoder reranker, korpus lebih lengkap, opsi model lokal penuh",
        ],
        "notes": "Tutup dengan kontribusi: chatbot layanan laboratorium berbahasa Indonesia yang jawabannya dapat diaudit.",
    },
]


def build_pptx() -> None:
    prs = Presentation()
    prs.slide_width, prs.slide_height = PIn(13.333), PIn(7.5)
    blank = prs.slide_layouts[6]
    accent = PRGB(0x25, 0x63, 0xEB)
    ink = PRGB(0x1F, 0x29, 0x33)
    muted = PRGB(0x64, 0x74, 0x8B)

    for spec in SLIDES:
        slide = prs.slides.add_slide(blank)
        # accent bar
        bar = slide.shapes.add_shape(1, PIn(0), PIn(0), PIn(0.18), PIn(7.5))
        bar.fill.solid()
        bar.fill.fore_color.rgb = accent
        bar.line.fill.background()

        title_box = slide.shapes.add_textbox(PIn(0.7), PIn(0.45), PIn(12.0), PIn(0.9))
        tf = title_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = spec["title"]
        p.font.size = PPt(30)
        p.font.bold = True
        p.font.color.rgb = ink
        p.font.name = "Calibri"

        top = PIn(1.55)
        if spec.get("image"):
            img = ROOT / spec["image"]
            from PIL import Image

            with Image.open(img) as im:
                aspect = im.width / im.height
            # Clamp height to 5.3in so the figure never runs past the footer area.
            width_in = min(8.6, 5.3 * aspect)
            slide.shapes.add_picture(str(img), PIn(0.8), PIn(1.6), width=PIn(width_in))
            top = PIn(1.6)

        if spec.get("subtitle"):
            sub = slide.shapes.add_textbox(PIn(0.7), PIn(1.45), PIn(11.8), PIn(0.7))
            p = sub.text_frame.paragraphs[0]
            p.text = spec["subtitle"]
            p.font.size = PPt(18)
            p.font.color.rgb = muted
            p.font.name = "Calibri"
            top = PIn(2.5)

        bullets = spec.get("bullets") or []
        if bullets:
            left = PIn(9.7) if spec.get("image") else PIn(0.8)
            width = PIn(3.1) if spec.get("image") else PIn(11.8)
            body = slide.shapes.add_textbox(left, top, width, PIn(7.0) - top)
            tf = body.text_frame
            tf.word_wrap = True
            for i, text in enumerate(bullets):
                p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                p.text = f"• {text}"
                p.font.size = PPt(17 if spec.get("image") else 20)
                p.font.color.rgb = ink
                p.font.name = "Calibri"
                p.space_after = PPt(10)

        notes = slide.notes_slide.notes_text_frame
        notes.text = spec.get("notes", "")

    prs.save(PPTX)
    print("pptx:", PPTX, f"{PPTX.stat().st_size/1024:.0f} KB", f"{len(prs.slides.__iter__.__self__._sldIdLst)} slides")


if __name__ == "__main__":
    build_docx()
    build_pptx()
