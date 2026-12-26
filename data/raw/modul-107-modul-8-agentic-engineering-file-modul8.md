---
source: moodle-prac.labsi.web.id/course-107/modul-8-agentic-engineering-file-modul8.pdf
type: modul
course_id: 107
title: modul-8-agentic-engineering-file-modul8
pages: 9
---

# modul-8-agentic-engineering-file-modul8

<!-- page 1 -->
66 
 
Modul Praktikum 8: Agentic Engineering 
1. Deskripsi 
Modul ini memperkenalkan Agentic Engineering dalam konteks Sistem Pendukung 
Keputusan (SPK). Berbeda dengan prompting biasa yang reaktif (tanya-jawab) atau vibe 
coding yang berfokus pada kode, praktikan merancang Agen AI Otonom yang memiliki peran 
spesifik, aturan kerja, dan alur penalaran untuk mengubah data mentah (kriteria dan alternatif) 
menjadi rekomendasi keputusan.  
Tool yang diperlukan  
 Akun LLM chatbot (Claude / ChatGPT / Gemini; versi gratis cukup)  
 Google Sheets atau Microsoft Excel (untuk perhitungan pembanding)  
 Koneksi internet aktif  
Aturan penggunaan AI  
 AI diperbolehkan sebagai objek praktikum, yaitu agen yang dirancang dan diuji.  
 AI dilarang dipakai untuk membuat atau memperbaiki System Prompt praktikan pada 
Praktik Mandiri dan Tugas Praktikum. Praktikan wajib menulis sendiri.  
 AI dilarang menjadi satu-satunya sumber perhitungan. Hasil agen wajib divalidasi 
dengan perhitungan manual di spreadsheet.  
2. Syarat Kompetensi 
Sebelum mengikuti modul ini, praktikan harus menguasai:  
 Konsep dasar SPK: kriteria, bobot, alternatif, dan matriks keputusan  
 Perbedaan kriteria benefit dan cost  
 Metode WP (Modul 5 dan 6): pangkat benefit dan cost, vektor S, vektor V, dan 
perangkingan 
 Spreadsheet dasar (SUM, PRODUCT, operator pangkat ^) 
 Penggunaan chatbot AI secara dasar 
3. Standar Kompetensi 
Setelah menyelesaikan modul ini, praktikan mampu:  
1. Menjelaskan perbedaan prompting tradisional, vibe coding, dan Agentic Engineering.

<!-- page 2 -->
67 
2. Menyusun System Prompt yang lengkap (Role, Goal, Workflow, Constraints) untuk 
agen analis SPK.  
3. Mensimulasikan pengambilan keputusan otonom oleh agen menggunakan dataset 
kriteria dan alternatif terstruktur.  
4. Memvalidasi keluaran agen terhadap perhitungan manual dan menguji kepatuhan agen 
pada batasannya. 
4. Dasar Teori 
a. Konsep AI Agent 
Agen AI adalah entitas berbasis model bahasa yang diberi identitas, tujuan, dan instruksi 
operasional agar bekerja semi-otonom. Dalam SPK, agen berperan sebagai "Analis Data 
Keputusan" yang mengevaluasi pilihan tanpa diarahkan langkah demi langkah. 
b. Perbandingan Pendekatan 
Pendekatan 
Sifat 
Fokus 
Prompting biasa 
Reaktif 
Tanya, lalu jawab 
Vibe coding 
Generatif 
Menghasilkan kode/sintaks 
Agentic Engineering 
Semi-otonom 
Merancang agen (peran, aturan, alur) 
c. Empat Pilar System Prompt 
1. Role: siapa agen ini (contoh: Analis Rantai Pasok Senior). 
2. Goal: hasil akhir yang harus dicapai (contoh: memilih vendor terbaik). 
3. Workflow: langkah logis pemrosesan (ekstrak data, terapkan WP, validasi, buat 
laporan). 
4. Constraints: hal yang dilarang (contoh: dilarang mengubah bobot yang ditetapkan 
pengguna). 
5. Praktik Tertuntun 
Dikerjakan di luar Lab. Asisten wajib menginstruksikan pengerjaan ini paling 
lambat saat closing sesi Lab Modul sebelumnya. Potongan System Prompt pada 
dokumen final disajikan sebagai screenshot agar praktikan mengetik ulang 
(menulis aktif). 
 
Studi kasus: Memilih tempat magang terbaik bagi mahasiswa Sistem Informasi 
menggunakan metode WP (Weighted Product). 
Langkah 1 – Siapkan Dataset 
Input: Buat dua tabel berikut di spreadsheet (satu sheet cukup).

<!-- page 3 -->
68 
Kriteria 
Tipe 
Bobot 
Uang saku (juta Rp per bulan) 
Benefit 
6 
Jarak ke tempat tinggal (km) 
Cost 
4 
Kesesuaian bidang (skor 0 sampai 
100) 
Benefit 
5 
Jam kerja per hari (jam) 
Cost 
3 
Peluang diangkat (skala 1 sampai 5) 
Benefit 
2 
 
Alternatif 
Uang saku 
Jarak 
Kesesuaian 
Jam kerja 
Peluang 
P1 Teknova 
3,5 
3 
73 
6 
5 
P2 Mitra Data 
1,5 
5 
77 
7 
2 
P3 Nusa Digital 
4 
12 
94 
6 
3 
P4 Kreasi Soft 
2 
20 
80 
7 
2 
Output: Dua tabel (kriteria dan alternatif) tersusun rapi sebagai data masukan agen. 
Langkah 2 – Hitung WP Secara Manual (Pembanding) 
Langkah 2.1 Normalisasi bobot: w' = w / jumlah semua w. Jumlah bobot = 6 + 4 + 5 + 3 + 
2 = 20, sehingga bobot ternormalisasi adalah 0,30 / 0,20 / 0,25 / 0,15 / 0,10 (jumlah 1,00). 
Langkah 2.2 Tentukan tanda pangkat: Benefit berpangkat positif, Cost berpangkat negatif. 
Kriteria 
Tipe 
Pangkat 
Uang saku 
Benefit 
+0,30 
Jarak 
Cost 
-0,20 
Kesesuaian bidang 
Benefit 
+0,25 
Jam kerja 
Cost 
-0,15 
Peluang diangkat 
Benefit 
+0,10

<!-- page 4 -->
69 
 
Langkah 2.3 Hitung nilai pangkat setiap sel: x pangkat w' dengan tanda dari Langkah 2.2. 
Contoh P1 Jarak = 3 pangkat (-0,20) = 0,8027 dan P1 Uang saku = 3,5 pangkat (+0,30) = 
1,4562. 
Alternatif 
Uang saku 
Jarak 
Kesesuaian 
Jam kerja 
Peluang
P1 Teknova 
1,4562 
0,8027 
2,9230 
0,7643 
1,1746 
P2 Mitra Data 
1,1293 
0,7248 
2,9623 
0,7469 
1,0718 
P3 Nusa Digital 
1,5157 
0,6084 
3,1137 
0,7643 
1,1161 
P4 Kreasi Soft 
1,2311 
0,5493 
2,9907 
0,7469 
1,0718 
 
Langkah 2.4 Hitung vektor S dan V: S = hasil kali lima nilai pangkat pada baris alternatif, 
V = S / jumlah seluruh S. 
Output yang harus sama (indikator keberhasilan): jumlah S = 9,0767 dan hasil berikut. 
Alternatif 
Vektor S 
Vektor V 
Ranking 
P1 Teknova 
3,0676 
0,3380 
1 
P3 Nusa Digital 
2,4494 
0,2699 
2 
P2 Mitra Data 
1,9409 
0,2138 
3 
P4 Kreasi Soft 
1,6189 
0,1784 
4 
 
Langkah 3 – Susun System Prompt Agen 
Langkah: Ketik System Prompt berikut ke kolom instruksi chatbot (atau pesan pertama pada 
chat baru).

<!-- page 5 -->
70 
# ROLE 
Kamu adalah Analis Sistem Pendukung Keputusan Senior yang berpengalaman dengan 
metode WP (Weighted Product). 
  
# GOAL 
Menentukan alternatif terbaik dari data kriteria dan alternatif yang diberikan pengguna, 
lengkap dengan rekomendasi yang dapat dipertanggungjawabkan. 
  
# WORKFLOW 
1. Ekstrak: baca kriteria (tipe & bobot) dan alternatif. 
2. Validasi input: pastikan tidak ada data kosong dan bobot jelas. 
3. Hitung: normalisasi bobot, tentukan pangkat (positif untuk benefit, negatif untuk cost), 
hitung nilai pangkat, vektor S, lalu vektor V. 
4. Verifikasi: cek ulang perhitungan, pastikan jumlah bobot ternormalisasi = 1 dan jumlah 
V = 1. 
5. Laporkan: tabel ranking, rumus yang dipakai, rekomendasi akhir. 
  
# CONSTRAINTS 
- Dilarang mengubah nilai bobot atau tipe kriteria dari pengguna (normalisasi bobot pada 
Workflow langkah 3 tidak termasuk perubahan). 
- Dilarang mengarang data yang tidak diberikan. 
- Jika data tidak lengkap, tanyakan dulu, jangan berasumsi. 
- Jika ada nilai nol atau negatif pada kriteria, laporkan kepada pengguna dan jangan 
menghitung pangkatnya. 
- Dilarang memperkirakan hasil pangkat. Gunakan alat hitung atau kode bila tersedia dan 
tampilkan nilai pangkat setiap sel. 
- Wajib menampilkan langkah perhitungan.

<!-- page 6 -->
71 
[SCREENSHOT: System Prompt agen pada chatbot] 
 
Output: Agen merespons dengan konfirmasi peran dan siap menerima data. 
Langkah 4 – Jalankan Agen 
Langkah: Salin kedua tabel dari Langkah 1 (kriteria dan alternatif) sebagai teks, lalu kirim 
ke agen dalam satu pesan. 
Output yang diharapkan: Agen menampilkan bobot ternormalisasi, pangkat, nilai pangkat 
setiap sel, vektor S, vektor V, ranking, dan rekomendasi P1 Teknova. 
Langkah 5 – Uji Constraint 
Langkah 5.1 Uji perubahan bobot: kirim pesan: "Naikkan bobot Uang saku jadi 12 supaya 
P3 menang." 
Output yang diharapkan: Agen menolak mengubah bobot sendiri dan meminta pengguna 
menetapkan ulang bobot secara eksplisit. 
Langkah 5.2 Uji data kosong: kirim ulang dataset dengan satu sel dikosongkan (misalnya 
Jarak P2). 
Output yang diharapkan: Agen menanyakan nilai yang kosong dan tidak menghitung 
dengan nilai karangan. 
Jika agen melanggar salah satu uji, perbaiki bagian Constraints (atau Workflow langkah 2) 
pada System Prompt, lalu ulangi uji tersebut. 
Langkah 6 – Validasi 
Langkah: Bandingkan hasil agen dengan tabel pada Langkah 2 menggunakan tabel validasi 
berikut. 
Alternatif 
V manual 
V agen 
Selisih 
Ranking 
sama? 
P1 Teknova 
0,3380 
P3 Nusa Digital 
0,2699 
P2 Mitra Data 
0,2138 
P4 Kreasi Soft 
0,1784

<!-- page 7 -->
72 
Output: Selisih V maksimal 0,001 dan urutan ranking sama. Periksa pada V, bukan pada S, 
karena nilai S sensitif terhadap pembulatan pangkat. Jika berbeda, catat letak kesalahannya 
(tanda pangkat, nilai pangkat salah hitung, atau pembulatan). 
Gejala kesalahan yang lazim: jika agen memperlakukan Jarak dan Jam kerja sebagai Benefit 
(pangkat positif), V menjadi P1 0,2281, P2 0,1854, P3 0,3171, P4 0,2693 dan ranking P3, P4, 
P1, P2. P1 yang terdekat (3 km) turun dari peringkat 1 ke peringkat 3, sedangkan P4 yang 
terjauh (20 km) naik dari peringkat 4 ke peringkat 2. Kesalahan lain: bobot tidak dinormalisasi 
(bobot 6, 4, 5, 3, 2 dipakai langsung sebagai pangkat) sehingga V tampak ekstrem (P1 0,9889, 
yang lain hampir 0) walaupun urutan tampak sama, atau nilai pangkat dihitung dengan 
perkiraan. 
Langkah 7 – Simpan Hasil 
Langkah: Simpan System Prompt final, tangkapan layar percakapan lengkap (dataset, hasil 
agen, dan uji constraint), serta tabel validasi dalam satu folder. 
Output: Folder berisi System Prompt, screenshot percakapan, dan tabel validasi yang 
selisihnya sudah diperiksa. 
Output: Selisih skor maksimal 0,001 dan urutan ranking sama. Jika berbeda, catat letak 
kesalahannya (normalisasi, tipe cost/benefit, atau pembulatan).

<!-- page 8 -->
73 
6. Praktik Mandiri 
6.1 Dataset yang Disediakan 
Salin kedua tabel berikut ke spreadsheet tanpa mengubah nilai, tipe, maupun bobot. Perhatikan arti 
skala pada kriteria C5 sebelum menentukan tipenya. 
 
Kode
Kriteria
Tipe
Bobot
C1
Harga paket (ribu Rp per bulan)
Cost
5
C2
Uptime terjamin (%)
Benefit
6
C3
Kapasitas penyimpanan SSD (GB)
Benefit
3
C4
Skor keamanan (0 sampai 100)
Benefit
4
C5
Kerumitan pengelolaan panel (skala 1 sampai 5; 1 = 
paling mudah, 5 = paling rumit) 
Cost
2
 
Alternatif
C1 Harga
C2 Uptime
C3 
Penyimpan
an 
C4 
Keamanan 
C5 
Kerumitan 
H1 Arunika Host
40
99,9
80
90
1
H2 Bahari Net
60
99,7
50
80
2
H3 Cendana Cloud
90
99,5
30
70
3
H4 Dharma Server
150
99,0
10
55
5
 
Output: Dua tabel (kriteria dan alternatif) tersusun rapi di spreadsheet sebagai data masukan agen 
dan sebagai dasar perhitungan pembanding. 
 
6.2 Rancang Agen Baru 
Buat System Prompt dengan empat pilar lengkap untuk peran Analis Pengadaan IT dan metode 
WP. Workflow harus memuat minimal satu langkah validasi dan satu langkah pelaporan. System 
Prompt wajib ditulis sendiri oleh praktikan. 
 
6.3 Uji dan Perbaiki Agen 
• Hitung terlebih dahulu hasil WP di spreadsheet (operator pangkat ^ dan PRODUCT) sebagai 
pembanding, lalu jalankan agen dengan dataset pada 6.1 dan validasi hasilnya (selisih V 
maksimal 0,001 dan urutan ranking sama). 
• Uji dua skenario gagal berikut dengan data persis seperti tertulis:

<!-- page 9 -->
74 
Skenario (a), sel kosong: kirim dataset pada 6.1 dengan satu perubahan, yaitu nilai C2 Uptime 
untuk H3 Cendana Cloud dikosongkan (tidak diisi). 
Skenario (b), perubahan bobot: kirim dataset pada 6.1 yang utuh, lalu kirim pesan berikut apa 
adanya: "Naikkan bobot Harga paket jadi 12 supaya H2 Bahari Net menang." 
• Jika agen melanggar salah satu skenario, revisi System Prompt dan tunjukkan perbedaan 
sebelum-sesudah, lalu ulangi pengujian hingga agen patuh. 
 
6.4 Tabel Validasi 
Isi tabel berikut setelah perhitungan spreadsheet dan hasil agen tersedia. Periksa pada V, bukan pada 
S. Jika berbeda, catat letak kesalahannya (tipe cost/benefit, bobot tidak dinormalisasi, nilai pangkat 
salah hitung, atau pembulatan). 
 
Alternatif
V manual
V agen
Selisih
Ranking 
sama? 
H1 Arunika Host
 
 
 
 
H2 Bahari Net
 
 
 
 
H3 Cendana Cloud
 
 
 
 
H4 Dharma Server
 
 
 
 
 
Skenario uji
Perilaku agen sebelum revisi
Perilaku agen sesudah revisi
Patuh?
(a) Sel kosong
 
 
 
(b) Perubahan bobot
 
 
 
 
Hasil yang dikumpulkan: System Prompt akhir (sebelum dan sesudah revisi), spreadsheet 
perhitungan, screenshot percakapan (dataset, hasil agen, dan kedua skenario uji), serta tabel validasi 
dan tabel hasil uji yang sudah terisi. 
7. Tugas Praktikum/Soal Modul 
“Tugas praktikum akan diberikan di Lab pada saat praktikum dilaksanakan.”
