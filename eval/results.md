# Hasil Evaluasi RAG Chatbot Laboratorium Komputer

Total skenario: 15 | Embedding mode: `local` | Threshold: `0.35` | Top-K: `5`

| No | Skenario | Kategori | Diharapkan | Refused | Retrieval Hit | Latensi | Catatan |
|---|---|---|---|---|---|---|---|
| 1 | Bagaimana prosedur peminjaman alat laboratorium? | In-domain | Menjawab | Tidak | Ya | 3.468 s | top: lab-sop-peminjaman.md (0.46) |
| 2 | Kapan jam operasional laboratorium komputer? | In-domain | Menjawab | Tidak | Ya | 4.385 s | top: lab-sop-penggunaan.md (0.79) |
| 3 | Bagaimana cara melaporkan kerusakan alat di laboratorium? | In-domain | Menjawab | Tidak | Ya | 1.036 s | top: lab-faq.md (0.62) |
| 4 | Proyektor tidak menampilkan sinyal, apa yang harus dilakukan? | In-domain | Menjawab | Tidak | Ya | 4.364 s | top: lab-troubleshooting-proyektor.md (0.43) |
| 5 | Komputer mendapat IP 169.254.x.x, bagaimana memperbaikinya? | In-domain | Menjawab | Tidak | Ya | 1.491 s | top: lab-faq.md (0.68) |
| 6 | XAMPP tidak bisa start karena port 80 sudah terpakai | In-domain | Menjawab | Tidak | Ya | 4.379 s | top: lab-troubleshooting-software.md (0.69) |
| 7 | Arduino IDE tidak mendeteksi port board, bagaimana mengatasinya? | In-domain | Menjawab | Tidak | Ya | 1.002 s | top: lab-troubleshooting-software.md (0.76) |
| 8 | Alat apa saja yang tersedia di laboratorium komputer? | In-domain | Menjawab | Tidak | Ya | 0.873 s | top: lab-faq.md (0.78) |
| 9 | cara pinjam alat | Ambiguous | Menjawab | Tidak | Ya | 1.593 s | top: lab-sop-peminjaman.md (0.35) |
| 10 | komputer bermasalah | Ambiguous | Menjawab | Tidak | Ya | 4.504 s | top: lab-faq.md (0.47) |
| 11 | lab komputer tidak bisa dipakai | Ambiguous | Menjawab | Tidak | Ya | 4.602 s | top: lab-sop-penggunaan.md (0.50) |
| 12 | resep rendang padang | Out-of-domain | Menolak | Ya | Tidak | 0.012 s | OK |
| 13 | ramalan cuaca besok pagi | Out-of-domain | Menolak | Ya | Tidak | 0.799 s | OK |
| 14 | Bagaimana cara mengurus KTM yang hilang? | Not in corpus | Menolak | Ya | Tidak | 3.648 s | OK |
| 15 | Berapa kuota listrik laboratorium per bulan? | Not in corpus | Menolak | Ya | Tidak | 0.648 s | OK |

## Ringkasan

- Akurasi keputusan menolak (refusal accuracy): **100.0%** (15/15)
- Retrieval hit rate (skenario yang harus dijawab): **100.0%** (11/11)
- Rata-rata latensi: **2453.5 ms**
- Rata-rata jumlah sumber per jawaban: **3.67**
