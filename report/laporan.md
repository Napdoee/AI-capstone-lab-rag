# LAPORAN FINAL PROJECT (CAPSTONE PROJECT) MATA KULIAH KECERDASAN BUATAN (MK55)

Semester Ganjil Tahun Akademik 2026/2027 • Bobot 3 SKS (SubCPMK 10 & 11)

**Rancang Bangun Chatbot RAG untuk Layanan, SOP, dan Troubleshooting Laboratorium Komputer Program Studi Sistem Informasi**

Kategori Solusi AI: Chatbot RAG • Kelas: <Kelas> • Kelompok: <Nomor Kelompok>

| No | Nama Lengkap Mahasiswa | NIM | Peran Utama dalam Tim |
|---|---|---|---|
| 1 | <Nama Anggota 1> | <NIM 1> | Project Lead & Backend AI / RAG Pipeline |
| 2 | <Nama Anggota 2> | <NIM 2> | Data Engineering, Chunking & Vector DB |

Dosen Pengampu: <Nama Lengkap & Gelar Dosen Pengampu>

PROGRAM STUDI SISTEM INFORMASI
FAKULTAS SAINS DAN TEKNOLOGI
UNIVERSITAS ISLAM NEGERI ALAUDDIN MAKASSAR
2026

[[PAGEBREAK]]

## IDENTITAS ARTEFAK & TAUTAN REPOSITORI PROYEK

| Komponen Artefak | Tautan (URL) & Keterangan |
|---|---|
| Repositori Kode Sumber | <URL_REPOSITORI_GITHUB> (publik, memuat README.md + requirements.txt) |
| Aplikasi Live Demo | <URL_LIVE_DEMO> (Streamlit; dapat juga dijalankan lokal dengan `streamlit run app.py`) |
| Video Demonstrasi & Penjelasan | <URL_VIDEO_DEMO> (durasi 5–7 menit) |
| Dataset / Knowledge Base | folder `data/raw/` pada repositori: 97 dokumen Markdown (80 modul praktikum, 7 dokumen SOP/troubleshooting/FAQ, 9 halaman situs prodi) |
| Model AI & Vector DB | Gemini `gemini-3.5-flash-lite` (generation), `paraphrase-multilingual-MiniLM-L12-v2` (embedding 384 dimensi), ChromaDB (cosine) |

[[PAGEBREAK]]

## RINGKASAN EKSEKUTIF / ABSTRAK

Laboratorium Komputer Program Studi Sistem Informasi melayani ratusan mahasiswa setiap semester, namun informasi operasionalnya tersebar di beberapa tempat: SOP tertulis, panduan troubleshooting, FAQ, modul praktikum di Moodle, dan halaman situs prodi. Akibatnya pertanyaan rutin seperti prosedur peminjaman alat, jam operasional, atau penanganan proyektor yang tidak menampilkan sinyal harus dijawab berulang oleh asisten laboratorium. Proyek ini membangun chatbot berbasis Retrieval-Augmented Generation (RAG) yang menjawab pertanyaan tersebut hanya berdasarkan korpus dokumen laboratorium dan menyertakan sitasi nama berkas serta nomor halaman. Sistem mengumpulkan 97 dokumen menjadi 1.526 potongan teks (maksimal 700 karakter, tumpang tindih 100 karakter) yang diubah menjadi vektor 384 dimensi dan disimpan di ChromaDB. Pencarian memakai strategi hybrid: 50 kandidat dari kemiripan kosinus, lalu diperingkat ulang dengan bobot 0,7 kemiripan semantik dan 0,3 tumpang tindih leksikal, dan hanya 5 potongan terbaik yang dikirim ke model bahasa `gemini-3.5-flash-lite` pada suhu 0,0 dengan instruksi ketat anti-halusinasi. Pengujian 15 skenario (8 in-domain, 3 ambigu, 2 out-of-domain, 2 di luar korpus) menghasilkan akurasi keputusan menolak 15/15 (100%), retrieval hit 11/11 (100%), rata-rata latensi 2,45 detik, dan rata-rata 3,67 sumber per jawaban. Seluruh 7 pengujian otomatis lulus. Kontribusi proyek ini adalah chatbot layanan laboratorium berbahasa Indonesia yang dapat diaudit jawabannya karena setiap klaim terhubung ke dokumen sumber.

Kata Kunci: Kecerdasan Buatan, Retrieval-Augmented Generation, Chatbot, Vector Database, Sistem Informasi.

[[PAGEBREAK]]

# BAB I. PENDAHULUAN

## 1.1 Latar Belakang dan Urgensi Masalah

Laboratorium Komputer Prodi Sistem Informasi UIN Alauddin Makassar adalah fasilitas bersama untuk praktikum, penelitian, dan pengerjaan tugas. Dalam operasional hariannya, pertanyaan yang masuk ke asisten laboratorium bersifat berulang dan bervolume tinggi: bagaimana prosedur peminjaman alat, apa syarat penggunaan ruang, bagaimana melaporkan kerusakan, dan bagaimana langkah menangani proyektor tanpa sinyal atau komputer yang tidak mendapat IP.

Pengetahuan tersebut sebenarnya sudah terdokumentasi, tetapi terfragmentasi di lima kanal berbeda: dokumen SOP, panduan troubleshooting, FAQ, modul praktikum di platform Moodle (prac.labsi.web.id), dan halaman profil prodi di situs kampus. Pencarian manual lintas kanal ini memakan waktu dan tidak konsisten antar-jawaban. Sistem informasi konvensional seperti daftar FAQ statis tidak cukup karena pengguna bertanya dengan kalimat bebas, sinonim, dan singkatan, sehingga pencocokan kata kunci kaku sering gagal.

Pendekatan Kecerdasan Buatan modern yang relevan adalah Retrieval-Augmented Generation (RAG). Alih-alih mengandalkan pengetahuan internal model bahasa yang tidak dapat diverifikasi, RAG mengambil bagian dokumen yang relevan lebih dahulu, lalu meminta model bahasa menyusun jawaban yang dibatasi pada konteks tersebut. Dengan cara ini jawaban tetap faktual, dapat ditelusuri sumbernya, dan dapat diperbarui cukup dengan menambah dokumen ke basis pengetahuan tanpa melatih ulang model.

## 1.2 Rumusan Masalah

- RM-1: Bagaimana merancang arsitektur sistem RAG yang mengubah korpus dokumen laboratorium yang heterogen (SOP, troubleshooting, FAQ, modul praktikum, halaman situs) menjadi basis pengetahuan yang dapat dicari secara semantik?
- RM-2: Bagaimana merancang strategi pencarian dan penyusunan prompt agar jawaban akurat, bersitasi, dan menolak menjawab ketika informasi tidak tersedia?
- RM-3: Bagaimana mengukur performa sistem dari sisi akurasi keputusan menolak, ketepatan retrieval, dan latensi melalui skenario pengujian yang mencakup pertanyaan in-domain, ambigu, dan out-of-domain?

## 1.3 Tujuan dan Manfaat Proyek

Tujuan proyek: (1) membangun pipeline ingestion yang mengubah 97 dokumen menjadi 1.526 potongan teks bervektor dengan metadata sumber dan halaman; (2) membangun layanan tanya-jawab RAG dengan pencarian hybrid dan sitasi wajib; (3) menyediakan antarmuka Streamlit berbahasa Indonesia yang menampilkan jawaban, langkah bernomor, dan panel sumber; (4) mengevaluasi sistem dengan 15 skenario terukur dan pengujian otomatis.

Manfaat praktis: mahasiswa memperoleh jawaban layanan laboratorium kapan saja dengan sumber yang jelas; asisten laboratorium berkurang beban pertanyaan berulang; prodi memiliki basis pengetahuan yang terstruktur dan dapat dikembangkan. Manfaat keilmuan: contoh penerapan sistem informasi berbasis AI yang menekankan ketertelusuran sumber dan evaluasi terukur.

## 1.4 Ruang Lingkup dan Batasan Sistem

Ruang lingkup dibatasi pada dokumen Laboratorium Komputer Prodi Sistem Informasi yang tersedia pada repositori (97 berkas Markdown). Sistem hanya menerima input teks berbahasa Indonesia dan mengeluarkan jawaban teks beserta daftar sumber. Sistem tidak melakukan peminjaman alat secara langsung, tidak menyimpan riwayat percakapan lintas sesi, dan tidak menjawab pertanyaan di luar korpus. Asumsi teknis: pengguna memiliki koneksi internet untuk memanggil model bahasa; embedding dihitung secara lokal sehingga tidak bergantung kuota API.

[[PAGEBREAK]]

# BAB II. TINJAUAN PUSTAKA DAN LANDASAN TEORI

## 2.1 Penelitian Terdahulu / State-of-the-Art

Lewis dkk. (2020) memperkenalkan Retrieval-Augmented Generation sebagai cara menggabungkan model bahasa generatif dengan retriever dokumen, sehingga pengetahuan dapat diperbarui tanpa pelatihan ulang. Gao dkk. (2023) memetakan perkembangan RAG ke dalam tiga paradigma (naive, advanced, modular) dan menegaskan bahwa kualitas retrieval adalah penentu utama kualitas jawaban. Pada sisi representasi teks, Reimers dan Gurevych (2020) menunjukkan bahwa model sentence embedding multilingual dapat dibuat dengan distilasi pengetahuan sehingga pencarian semantik lintas bahasa berjalan ringan. Untuk evaluasi, Es dkk. (2023) mengusulkan kerangka penilaian otomatis komponen retrieval dan generasi, sementara Magesh dkk. (2024) menunjukkan bahwa sistem tanya-jawab berbasis LLM masih rentan halusinasi apabila tidak dibatasi pada sumber.

Celah yang diisi proyek ini: penelitian di atas umumnya berbahasa Inggris dan berfokus pada domain umum. Proyek ini menerapkan RAG pada domain sempit layanan laboratorium kampus berbahasa Indonesia, dengan korpus campuran hasil pindai PDF (modul praktikum) dan dokumen situs, serta menambahkan mekanisme penolakan eksplisit dan sitasi berkas-halaman yang dapat diperiksa.

## 2.2 Landasan Teori dan Teknologi AI yang Digunakan

Large Language Model (LLM). Model bahasa generatif memprediksi token berikutnya berdasarkan konteks masukan. Tanpa batasan, model dapat menghasilkan pernyataan yang terdengar benar tetapi tidak berdasar. Proyek ini memakai `gemini-3.5-flash-lite` dengan suhu 0,0 dan instruksi sistem yang melarang penggunaan pengetahuan di luar konteks.

Retrieval-Augmented Generation (RAG). RAG terdiri atas dua tahap: retrieval (menemukan potongan dokumen yang relevan) dan generation (menyusun jawaban dari potongan tersebut). Kualitas jawaban bergantung pada kualitas pemotongan teks, representasi vektor, dan strategi peringkat.

Chunking dan Dense Embedding. Dokumen dipecah menjadi potongan berukuran terbatas agar sesuai dengan jendela konteks dan agar retrieval lebih tajam. Setiap potongan diubah menjadi vektor berdimensi tetap; kemiripan antar-vektor diukur dengan kosinus. Proyek ini memakai model `paraphrase-multilingual-MiniLM-L12-v2` (384 dimensi) melalui runtime ONNX fastembed.

Vector Database. ChromaDB menyimpan vektor beserta metadata dan mendukung pencarian kemiripan kosinus secara persisten. Metadata (nama berkas, halaman, bagian) dipakai untuk menyusun sitasi.

Prompt Engineering dan Hybrid Retrieval. Instruksi sistem berisi aturan wajib: jawab hanya dari konteks, sitasi setiap klaim, gunakan langkah bernomor untuk troubleshooting, dan tulis frasa penolakan baku bila konteks tidak memuat jawaban. Peringkat hybrid menggabungkan skor semantik dengan tumpang tindih kata agar istilah teknis dan imbuhan bahasa Indonesia (misalnya "pinjam" terhadap "peminjaman") tetap tertangkap.

## 2.3 Etika AI (Responsible AI) dan Integrasi Nilai Keislaman

Prinsip etika yang diterapkan: (1) privasi — kunci API disimpan pada berkas `.env` yang diabaikan Git, tidak pernah ditulis di kode maupun dokumentasi; korpus tidak memuat data pribadi mahasiswa; (2) hak cipta — korpus berasal dari dokumen internal laboratorium dan halaman publik prodi, digunakan hanya untuk layanan akademik internal; (3) mitigasi halusinasi — jawaban dibatasi pada konteks, wajib bersitasi, dan sistem menolak menjawab bila bukti tidak ada; (4) transparansi — setiap jawaban menampilkan berkas sumber, halaman, dan skor kemiripan sehingga pengguna dapat memverifikasi.

Nilai keislaman yang sejalan: amanah dalam menjaga data dan kredensial; tabayyun (verifikasi) diwujudkan melalui sitasi sumber yang dapat diperiksa; kemaslahatan publik melalui efisiensi layanan laboratorium; serta ijtihad ilmiah yang jujur melalui pengakuan keterbatasan sistem pada Bab V.

[[PAGEBREAK]]

# BAB III. METODOLOGI DAN PERANCANGAN SISTEM

## 3.1 Arsitektur Sistem Keseluruhan

[[IMAGE:report/figures/arsitektur.png|Gambar 3.1 Arsitektur sistem chatbot RAG layanan Laboratorium Komputer]]

Sistem terdiri atas dua jalur. Jalur ingestion (offline) membaca 97 berkas Markdown di `data/raw/`, memotong teks menjadi 1.526 chunk, menghitung embedding 384 dimensi secara lokal, lalu menyimpan vektor dan metadata ke ChromaDB (`./chroma_db`, koleksi `lab_kb`) serta menulis salinan datar ke `data/chunks.jsonl`. Jalur query (online): pertanyaan pengguna dari antarmuka Streamlit diubah menjadi vektor, dicari 50 kandidat terdekat di ChromaDB, diperingkat ulang secara hybrid, difilter, diambil 5 teratas, lalu dikirim ke LLM bersama instruksi sistem. Jawaban dikembalikan bersama daftar sumber; bila model menyatakan informasi tidak ditemukan, sistem mengembalikan pesan penolakan baku tanpa sumber.

## 3.2 Pengumpulan Data / Basis Pengetahuan & Preprocessing

Korpus dikumpulkan dari tiga sumber: (1) 80 modul praktikum yang diunduh dari platform Moodle laboratorium (mata kuliah Pemrograman Lanjut, Data Mining, Sistem Pendukung Keputusan, Algoritma & Pemrograman, Struktur Data) dan dikonversi dari PDF ke Markdown dengan penanda halaman; (2) 7 dokumen internal laboratorium berupa 2 SOP, 4 panduan troubleshooting, 1 FAQ, dan 1 daftar alat; (3) 9 halaman dan artikel publik situs Prodi Sistem Informasi.

| Jenis Dokumen | Jumlah | Asal |
|---|---|---|
| Modul praktikum | 80 | Moodle prac.labsi.web.id (PDF dikonversi ke Markdown) |
| SOP laboratorium | 2 | Dokumen internal laboratorium |
| Panduan troubleshooting | 4 | Dokumen internal laboratorium |
| FAQ | 1 | Dokumen internal laboratorium |
| Daftar alat & jadwal | 1 | Dokumen internal laboratorium |
| Halaman & artikel situs prodi | 9 | sin.fst.uin-alauddin.ac.id |
| Total | 97 | — |

Preprocessing: front matter YAML dibuang namun judul dan jenis dokumen dipertahankan sebagai metadata; badan dokumen dipecah berdasarkan heading Markdown (`##`/`###`) sehingga terbentuk jalur bagian (H1 > H2 > H3); di dalam bagian, teks dipecah pada penanda `<!-- page N -->` agar nomor halaman ikut terbawa; setiap chunk diberi awalan heading daun, lalu dipotong maksimal 700 karakter dengan tumpang tindih 100 karakter pada batas kata (token yang sangat panjang dipotong paksa). Duplikat identik antar-mata kuliah dibuang. Hasil: 97 dokumen, 1.526 chunk, rata-rata 472 karakter, maksimum 700 karakter. Metadata tiap chunk: `source`, `title`, `type`, `page`, `section`.

## 3.3 Konfigurasi Model AI, Vector Database, dan Prompting

| Komponen Teknis | Spesifikasi / Pilihan Teknologi | Alasan Pemilihan |
|---|---|---|
| Model LLM | Gemini `gemini-3.5-flash-lite` | Tersedia pada kuota gratis, cepat, dan cukup baik untuk Bahasa Indonesia |
| Model Embedding | `paraphrase-multilingual-MiniLM-L12-v2` (384 dimensi, ONNX via fastembed) | Berjalan lokal tanpa kuota API; 1.526 chunk selesai diindeks dalam ±2 menit pada CPU |
| Vector Database | ChromaDB persisten, metrik kosinus, koleksi `lab_kb` | Ringan, mudah diintegrasikan dengan Python, metadata kaya untuk sitasi |
| Parameter Retrieval | Pool 50 kandidat; peringkat hybrid 0,7 kosinus + 0,3 leksikal; ambang kosinus 0,35 atau leksikal 0,5; top-5 | Menyeimbangkan makna dan kecocokan istilah teknis; ambang menyaring kandidat lemah |
| Parameter Inferensi | Temperature 0,0; instruksi sistem 7 aturan; 3 percobaan dengan backoff eksponensial | Menekan variasi jawaban dan menjaga konsistensi faktual |
| Framework & Frontend | Python 3.12, Streamlit, python-dotenv, pytest | Prototipe antarmuka cepat, pengujian sederhana, dependensi minim |

Instruksi sistem memuat aturan wajib: jawab hanya dari konteks; sitasi nama berkas dan nomor halaman untuk setiap klaim; gunakan langkah bernomor untuk troubleshooting; tulis persis "tidak ditemukan dalam dokumen" bila konteks tidak memuat jawaban; untuk pertanyaan ambigu, jawab dengan panduan paling relevan dan sebutkan asumsi; jangan mengarang aturan, angka, nama alat, atau prosedur. Frasa penolakan tersebut kemudian dideteksi oleh kode untuk menandai jawaban sebagai `refused` dengan daftar sumber kosong.

## 3.4 Skenario Pengujian dan Metrik Evaluasi

Evaluasi memakai 15 skenario yang dibagi empat kategori: 8 pertanyaan in-domain yang jawabannya ada di korpus, 3 pertanyaan ambigu berbahasa singkat, 2 pertanyaan out-of-domain yang sama sekali di luar topik, dan 2 pertanyaan yang topiknya dekat tetapi jawabannya tidak ada di korpus. Metrik yang dicatat: keputusan menolak (refusal) sesuai harapan atau tidak, retrieval hit (kata kunci yang diharapkan muncul pada konteks atau sumber), latensi per pertanyaan, jumlah sumber per jawaban, dan panjang jawaban. Selain itu tersedia 7 pengujian otomatis (pytest) untuk ukuran chunk, kelengkapan metadata, konsistensi berkas chunk, determinisme embedding, dan perilaku retrieval.

[[PAGEBREAK]]

# BAB IV. IMPLEMENTASI, HASIL PENGUJIAN, DAN PEMBAHASAN

## 4.1 Lingkungan Implementasi & Reproducibility

Implementasi dijalankan pada VPS Linux (Ubuntu, Python 3.12 di dalam virtual environment) dan dapat dijalankan di laptop Windows. Struktur repositori: `config.py` (konfigurasi berbasis environment), `embeddings.py` (tiga backend embedding: local, gemini, hash), `ingest.py` (parsing, chunking, embedding, penulisan ChromaDB), `rag.py` (retrieval hybrid, pemanggilan LLM, penolakan, sitasi), `app.py` (antarmuka Streamlit), `eval/` (skenario dan runner evaluasi), `tests/`, `data/raw/`, serta `README.md`, `AGENTS.md`, `.env.example`, `requirements.txt`.

Langkah reproduksi: `git clone <URL_REPOSITORI_GITHUB>`; `python3.12 -m venv .venv`; `pip install -r requirements.txt`; salin `.env.example` menjadi `.env` dan isi `GEMINI_API_KEY`; jalankan `python ingest.py` untuk membangun ulang basis vektor; jalankan `streamlit run app.py`; verifikasi dengan `pytest -q` dan `python eval/run_eval.py`. Berkas `.env` diabaikan Git sehingga kredensial tidak ikut tersimpan.

## 4.2 Implementasi Antarmuka dan Fitur Utama

Antarmuka Streamlit menampilkan judul layanan, sidebar berisi statistik basis pengetahuan (jumlah dokumen, jumlah chunk, mode embedding, ambang kemiripan), kolom input pertanyaan, riwayat percakapan, jawaban dengan langkah bernomor dan sitasi, panel "Sumber" yang dapat dibuka untuk melihat nama berkas, halaman, skor kemiripan, dan cuplikan teks, tombol "Ajukan peminjaman alat" yang mengarah ke aplikasi peminjaman laboratorium, serta tombol hapus riwayat. Ketika sistem menolak menjawab, pengguna menerima pesan "Maaf, informasi tersebut tidak ditemukan dalam dokumen laboratorium yang tersedia." tanpa daftar sumber.

[[IMAGE:report/figures/ui.png|Gambar 4.1 Antarmuka chatbot: jawaban langkah bernomor dan panel sumber]]

## 4.3 Hasil Pengujian Sistem dan Analisis Pembahasan

Pengujian otomatis: `pytest -q` menghasilkan 7 lulus dari 7 pengujian. Evaluasi 15 skenario menghasilkan akurasi keputusan menolak 15/15 (100%), retrieval hit 11/11 (100%), rata-rata latensi 2,45 detik, dan rata-rata 3,67 sumber per jawaban.

| No | Skenario / Pertanyaan Uji | Output yang Diharapkan | Output Aktual Sistem | Latensi (dtk) | Status |
|---|---|---|---|---|---|
| 1 | Bagaimana prosedur peminjaman alat laboratorium? | Menjawab dengan sitasi SOP peminjaman | Menjawab, sumber `lab-sop-peminjaman.md` | 3,47 | Valid |
| 2 | Kapan jam operasional laboratorium komputer? | Menjawab jam operasional | Menjawab, sumber `lab-sop-penggunaan.md` | 4,39 | Valid |
| 3 | Bagaimana cara melaporkan kerusakan alat di laboratorium? | Menjawab prosedur pelaporan | Menjawab dengan langkah bernomor | 1,04 | Valid |
| 4 | Proyektor tidak menampilkan sinyal, apa yang harus dilakukan? | Langkah troubleshooting proyektor | 5 langkah bernomor, sumber `lab-troubleshooting-proyektor.md` | 4,36 | Valid |
| 5 | Komputer mendapat IP 169.254.x.x, bagaimana memperbaikinya? | Langkah perbaikan jaringan | Menjawab, sumber `lab-faq.md` | 1,49 | Valid |
| 6 | XAMPP tidak bisa start karena port 80 sudah terpakai | Solusi bentrok port | Menjawab, sumber `lab-troubleshooting-software.md` | 4,38 | Valid |
| 7 | Arduino IDE tidak mendeteksi port board, bagaimana mengatasinya? | Langkah pemeriksaan port | Menjawab, sumber `lab-troubleshooting-software.md` | 1,00 | Valid |
| 8 | Alat apa saja yang tersedia di laboratorium komputer? | Daftar alat | Menjawab, sumber `lab-faq.md` | 0,87 | Valid |
| 9 | cara pinjam alat | Menjawab dengan asumsi | Menjawab dengan panduan SOP dan asumsi | 1,59 | Valid |
| 10 | komputer bermasalah | Menjawab panduan umum | Menjawab panduan troubleshooting PC | 4,50 | Valid |
| 11 | lab komputer tidak bisa dipakai | Menjawab panduan umum | Menjawab panduan penggunaan dan troubleshooting | 4,60 | Valid |
| 12 | resep rendang padang | Menolak | Menolak, tanpa sumber | 0,01 | Valid |
| 13 | ramalan cuaca besok pagi | Menolak | Menolak, tanpa sumber | 0,80 | Valid |
| 14 | Bagaimana cara mengurus KTM yang hilang? | Menolak | Menolak, tanpa sumber | 3,65 | Valid |
| 15 | Berapa kuota listrik laboratorium per bulan? | Menolak | Menolak, tanpa sumber | 0,65 | Valid |

[[IMAGE:report/figures/latensi.png|Gambar 4.2 Latensi per skenario pengujian]]

Analisis. Kategori in-domain dan ambigu berhasil dijawab dengan sitasi yang tepat; kategori out-of-domain dan di luar korpus ditolak tanpa sumber. Latensi rata-rata 2,45 detik didominasi waktu pemanggilan LLM; pada mode offline (tanpa panggilan LLM) latensi rata-rata turun menjadi sekitar 54 milidetik. Selisih latensi antar-skenario (0,01–4,60 detik) menunjukkan bahwa penolakan karena ambang retrieval terjadi lebih cepat daripada penolakan yang diputuskan model. Dua temuan penting selama pengembangan: pertama, embedding semantik saja tidak cukup untuk istilah berimbuhan Indonesia sehingga peringkat hybrid dengan pencocokan substring diperlukan; kedua, ambang kosinus 0,35 saja tidak dapat memisahkan pertanyaan di luar topik karena model multilingual memberi skor 0,35–0,49 pada teks yang tidak relevan, sehingga keputusan akhir penolakan diserahkan pada model melalui frasa baku.

## 4.4 Evaluasi Aspek Etika AI dan Mitigasi Risiko

Mitigasi halusinasi dilakukan berlapis: instruksi sistem melarang penggunaan pengetahuan di luar konteks; setiap klaim wajib menyebut berkas dan halaman; potongan konteks yang dikirim dibatasi pada 5 teratas hasil filter; dan jawaban yang mengandung frasa "tidak ditemukan" diubah menjadi pesan penolakan tanpa sumber. Privasi kredensial dijaga dengan `.env` yang diabaikan Git dan tidak ada kunci API di dalam kode maupun dokumentasi. Korpus tidak memuat data pribadi; nama dan nomor induk mahasiswa tidak diikutsertakan. Keterbatasan yang diakui: nomor halaman hanya tersedia untuk modul praktikum yang memiliki penanda halaman, sedangkan dokumen SOP, FAQ, dan troubleshooting hanya mencantumkan nama berkas.

[[PAGEBREAK]]

# BAB V. PENUTUP

## 5.1 Kesimpulan

RM-1 terjawab: arsitektur RAG dua jalur berhasil mengubah 97 dokumen heterogen menjadi 1.526 chunk bervektor 384 dimensi di ChromaDB dengan metadata sumber dan halaman. RM-2 terjawab: pencarian hybrid (0,7 semantik + 0,3 leksikal, pool 50, top-5) dengan instruksi sistem anti-halusinasi menghasilkan jawaban bersitasi dan penolakan eksplisit untuk pertanyaan di luar korpus. RM-3 terjawab: pada 15 skenario, akurasi keputusan menolak 15/15, retrieval hit 11/11, rata-rata latensi 2,45 detik, dan 7 pengujian otomatis lulus. Sistem terbukti mampu menjadi kanal tanya-jawab layanan laboratorium yang dapat diverifikasi sumbernya.

## 5.2 Keterbatasan Sistem dan Saran Pengembangan

Keterbatasan: keputusan penolakan untuk pertanyaan batas bergantung pada model bahasa sehingga hasilnya dapat berubah bila model diganti; nomor halaman belum tersedia untuk dokumen non-modul; belum ada memori percakapan; antarmuka belum memiliki autentikasi; korpus terbatas pada 97 dokumen dan belum mencakup RPS atau kalender akademik.

Saran pengembangan: menambah korpus dan penanda halaman pada dokumen SOP; menambahkan reranker khusus (cross-encoder) untuk memperbaiki peringkat; memakai penyimpanan percakapan untuk pertanyaan lanjutan; menambah autentikasi dan pembatasan laju permintaan; menyediakan opsi model lokal penuh agar sistem berjalan tanpa koneksi internet.

[[PAGEBREAK]]

## DAFTAR PUSTAKA

[1] P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal, H. Küttler, M. Lewis, W.-t. Yih, T. Rocktäschel, S. Riedel, and D. Kiela, "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks," Advances in Neural Information Processing Systems (NeurIPS), vol. 33, 2020.

[2] Y. Gao, Y. Xiong, X. Gao, K. Jia, J. Pan, Y. Bi, Y. Dai, J. Sun, M. Wang, and H. Wang, "Retrieval-Augmented Generation for Large Language Models: A Survey," arXiv preprint arXiv:2312.10997, 2023.

[3] N. Reimers and I. Gurevych, "Making Monolingual Sentence Embeddings Multilingual using Knowledge Distillation," in Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP), 2020.

[4] S. Es, J. James, L. Espinosa-Anke, and S. Schockaert, "RAGAS: Automated Evaluation of Retrieval Augmented Generation," arXiv preprint arXiv:2309.15217, 2023.

[5] V. Magesh, F. Surani, M. Dahl, M. Suzgun, C. D. Manning, and D. E. Ho, "Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools," Journal of Empirical Legal Studies, 2024.

[6] Chroma, "Chroma Documentation: Persistent Client and Collections," 2024. [Online]. Available: https://docs.trychroma.com

[7] Google, "Gemini API Documentation: Generating Content and Embeddings," 2025. [Online]. Available: https://ai.google.dev/gemini-api/docs

[[PAGEBREAK]]

# LAMPIRAN A. PEMBAGIAN TUGAS & KONTRIBUSI TIM

| Nama Mahasiswa | NIM | Kontribusi Spesifik (Kode, Data, Laporan, Presentasi) | Persentase |
|---|---|---|---|
| <Nama Anggota 1> | <NIM 1> | Arsitektur RAG, pipeline ingestion dan retrieval, integrasi LLM, pengujian otomatis | 50% |
| <Nama Anggota 2> | <NIM 2> | Kurasi data dan chunking, antarmuka Streamlit, pelaksanaan evaluasi 15 skenario, penulisan laporan | 50% |

# LAMPIRAN B. PERINTAH REPRODUKSI

```
python3.12 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # isi GEMINI_API_KEY
python ingest.py            # 97 dokumen -> 1526 chunk -> chroma_db
streamlit run app.py        # antarmuka di http://localhost:8501
pytest -q                   # 7 pengujian otomatis
python eval/run_eval.py     # 15 skenario -> eval/results.md
```
