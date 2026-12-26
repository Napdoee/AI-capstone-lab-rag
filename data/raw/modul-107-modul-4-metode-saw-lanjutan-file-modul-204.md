---
source: moodle-prac.labsi.web.id/course-107/modul-4-metode-saw-lanjutan-file-modul_204.pdf
type: modul
course_id: 107
title: modul-4-metode-saw-lanjutan-file-modul_204
pages: 6
---

# modul-4-metode-saw-lanjutan-file-modul_204

<!-- page 1 -->
37 
 
Modul Praktikum 4: Metode SAW Lanjutan 
1. Deskripsi 
Modul ini melanjutkan Modul 3. Pada Modul 3 perhitungan SAW dikerjakan manual. 
Pada modul ini prosedur yang sama dipindahkan ke Microsoft Excel dalam bentuk 
template yang dapat dipakai untuk jumlah alternatif dan kriteria yang berbeda. Template 
memilih rumus normalisasi Benefit atau Cost secara otomatis berdasarkan sel jenis 
kriteria. Praktikan juga mempelajari pemeriksaan otomatis, konversi data kualitatif 
dengan tabel, dan analisis sensitivitas bobot dengan sel skenario. Hasil Excel dicocokkan 
dengan hasil manual Modul 3. 
Tool yang diperlukan: 
• Microsoft Excel 2016 atau yang lebih baru, atau LibreOffice Calc 
• Hasil perhitungan manual kasus laptop pada Modul 3 (sebagai pembanding) 
Aturan penggunaan AI: 
• Praktik Tertuntun: AI boleh dipakai untuk menjelaskan fungsi Excel dan arti 
pesan galat. AI tidak boleh dipakai untuk membuatkan seluruh workbook atau 
mengisi hasil. 
• Praktik Mandiri: AI boleh dipakai untuk memeriksa formula yang galat setelah 
dicoba sendiri. 
• Tugas Praktikum: AI tidak diperbolehkan. 
2. Syarat Kompetensi 
 Memahami rumus rumus yang digunakan  
 Memahami perbedaan data kriteria dengan data alternatif  
 Memahami perbedaan benefit dengan cost 
3. Standar Kompetensi 
 
Mahasiswa mampu melakukan perhitungan Menggunakan metode SAW pada 
suatu studi kasus 
4. Dasar Teori 
Metode Simple Additive Weighting (SAW) adalah salah satu metode dalam Multiple 
Attribute Decision Making (MADM) yang digunakan untuk membantu pengambilan 
keputusan ketika terdapat banyak alternatif dan kriteria.

<!-- page 2 -->
38 
Metode ini disebut juga metode penjumlahan terbobot, karena nilai akhir dari setiap 
alternatif diperoleh dengan menjumlahkan nilai setiap kriteria yang sudah dinormalisasi 
dan dikalikan dengan bobot kepentingannya. 
Kelebihan Simple Additive Weighting (SAW) 
SAW memiliki beberapa kelebihan diantaranya sebagai berikut. 
a. Penilaian akan lebih tepat karena didasarkan pada nilai kriteria dari bobot 
preferensi yang sudah ditentukan. 
b. Adanya perhitungan normalisasi matriks sesuai dengan nilai atribut (antara nilai 
benefit dan cost). 
c. Menentukan nilai bobot untuk setiap atribut, kemudian dilanjutkan dengan proses 
perangkingan yang akan menyeleksi alternatif terbaik dari sejumlah alternatif. 
Kekurangan Simple Additive Weighting (SAW) 
Adapun kekurangan yang dimiliki metode SAW sebagai berikut. 
a. Perhitungan bisa pakai angka pasti (crisp) atau angka tak pasti (fuzzy). 
b. Digunakan pada pembobotan lokal. 
c. Adanya perbedaan perhitungan normalisasi matriks sesuai dengan nilai atribut 
(antara nilai benefit dan cost). 
5. Praktik Tertuntun 
Kasus: Sama dengan Praktik Tertuntun Modul 3. Sebuah toko online memilih produk terbaik 
untuk dipromosikan di iklan utama. Alternatif: Laptop A, Laptop B, Laptop C. Kriteria: C1 
Harga (Cost), C2 Kualitas (Benefit), C3 Daya Tahan Baterai (Benefit), C4 Rating Konsumen 
(Benefit). Bobot: 0,30; 0,25; 0,20; 0,25. 
Tujuan: memindahkan perhitungan SAW manual Modul 3 ke Excel dengan formula, 
sehingga jenis kriteria (Cost atau Benefit) dikenali otomatis, kemudian mencocokkan hasilnya 
dengan hitungan manual. 
Langkah 1 – Siapkan Workbook dan Label Sheet 
1. Buat workbook baru, simpan dengan nama SAW_Laptop.xlsx. 
2. Ubah nama sheet pertama menjadi SAW. 
3. Isi label berikut. 
Sel
Isi
A1
Perhitungan SAW: Pemilihan Laptop
A3
Kriteria
B3:E3
Harga, Kualitas, Baterai, Rating
A4
Jenis
A5
Bobot (w)
F3
Total

<!-- page 3 -->
39 
Sel
Isi
A7
Matriks keputusan (X)
B7:E7
Harga, Kualitas, Baterai, Rating
A8:A10
Laptop A, Laptop B, Laptop C
A12
Nilai pembanding
A14
Normalisasi (R)
B14:E14
Harga, Kualitas, Baterai, Rating
A15:A17
Laptop A, Laptop B, Laptop C
A19
Nilai terbobot (w x r)
B19:E19
Harga, Kualitas, Baterai, Rating
A20:A22
Laptop A, Laptop B, Laptop C
A24
Hasil akhir
B24
V
C24
Peringkat
A25:A27
Laptop A, Laptop B, Laptop C
A29
Alternatif terbaik
 
Output: kerangka tabel berisi label saja, belum ada angka. 
Langkah 2 – Isi Jenis Kriteria dan Bobot 
Jenis kriteria ditentukan dengan pertanyaan uji pada Modul 3: "jika nilai makin besar, apakah 
makin diinginkan?" Ya berarti Benefit, tidak berarti Cost. 
Sel
B4
C4
D4
E4
Jenis
Cost
Benefit
Benefit
Benefit
Alasan
harga makin murah 
makin baik
skor tinggi lebih 
baik
baterai lebih lama lebih 
baik
rating tinggi lebih 
baik
 
Penulisan harus tepat Cost atau Benefit (huruf besar di awal, tanpa spasi tambahan) 
karena formula membandingkan teks tersebut. Agar tidak salah ketik, pilih B4:E4, klik Data, 
Data Validation, pilih Allow: List, lalu isi Source: Cost;Benefit. 
Isi bobot pada B5:E5. 
Sel
B5
C5
D5
E5
Bobot
0,30
0,25
0,20
0,25
 
Pemeriksaan bobot: 
1. Di F5 ketik =SUM(B5:E5). 
2. Di G5 ketik =IF(ROUND(F5;4)=1;"Bobot valid";"Periksa bobot"). 
Output: F5 bernilai 1 dan G5 menampilkan Bobot valid. 
Langkah 3 – Isi Matriks Keputusan (X) 
Ketik data pada B8:E10 (angka asli, bukan hasil hitung).

<!-- page 4 -->
40 
B (Harga, juta)
C (Kualitas)
D (Baterai, jam)
E (Rating)
8 (Laptop A)
8
85
6
4,5
9 (Laptop B)
7
80
7
4,0
10 (Laptop C)
9
90
5
4,8
 
Output: matriks X sama dengan matriks pada Langkah 3 Modul 3 (3 baris x 4 kolom). 
Langkah 4 – Hitung Nilai Pembanding Setiap Kriteria 
Rumus manual: Cost memakai nilai minimum, Benefit memakai nilai maksimum. 
1. Di B12 ketik =IF(B$4="Cost";MIN(B8:B10);MAX(B8:B10)). 
2. Salin B12 ke C12:E12 (tarik gagang isian ke kanan). 
Penjelasan formula: bila jenis pada baris 4 adalah Cost, Excel mengambil nilai terkecil 
kolom itu. Bila bukan, Excel mengambil nilai terbesar. Tanda $ pada B$4 mengunci baris 4 
agar jenis kriteria selalu dibaca dari baris tersebut, sedangkan kolomnya bergeser mengikuti 
sel yang disalin. 
Output: 
Sel
B12
C12
D12
E12
Pembanding
7 (minimum)
90 (maksimum)
7 (maksimum)
4,8 (maksimum)
 
Langkah 5 – Normalisasi Matriks (R) 
Rumus manual: Cost r = min / x. Benefit r = x / max. 
1. Di B15 ketik =IF(B$4="Cost";B$12/B8;B8/B$12). 
2. Salin B15 ke seluruh blok B15:E17 (tarik ke kanan, lalu ke bawah). 
Penjelasan $: B$4 dan B$12 dikunci barisnya agar jenis dan pembanding selalu diambil dari 
baris 4 dan 12. Sebaliknya B8 dibiarkan bergeser agar setiap sel membaca nilai alternatif yang 
sesuai. Satu formula yang sama berlaku untuk Cost maupun Benefit, karena pilihannya 
ditentukan oleh IF. 
Output: 
B (Harga)
C (Kualitas)
D (Baterai)
E (Rating)
15 (Laptop A)
0,875
0,944
0,857
0,938
16 (Laptop B)
1,000
0,889
1,000
0,833
17 (Laptop C)
0,778
1,000
0,714
1,000
 
Pemeriksaan: seluruh nilai antara 0 dan 1, dan setiap kolom memiliki satu nilai 1,000. 
Langkah 6 – Hitung Nilai Terbobot (w x r) 
Rumus manual: w(j) x r(i,j). 
1. Di B20 ketik =B$5*B15. 
2. Salin B20 ke seluruh blok B20:E22. 
Penjelasan: B$5 mengunci baris bobot (baris 5), sedangkan B15 bergeser mengikuti sel 
normalisasi yang bersesuaian.

<!-- page 5 -->
41 
Output: 
B (Harga)
C (Kualitas)
D (Baterai)
E (Rating)
20 (Laptop A)
0,263
0,236
0,171
0,234
21 (Laptop B)
0,300
0,222
0,200
0,208
22 (Laptop C)
0,233
0,250
0,143
0,250
 
Nilai ini dapat berselisih 0,001 dari hitungan manual Modul 3 karena Excel tidak 
membulatkan nilai antara, sedangkan hitungan manual memakai pembulatan tiga desimal. 
Langkah 7 – Hitung Nilai Preferensi (V) dan Peringkat 
Rumus manual: V(i) = jumlah dari w(j) x r(i,j). 
1. Di B25 ketik =SUM(B20:E20). Salin ke B26:B27. 
2. Di C25 ketik =RANK(B25;$B$25:$B$27;0). Salin ke C26:C27. 
Penjelasan RANK: angka 0 berarti peringkat diurutkan dari nilai terbesar. Rentang 
$B$25:$B$27 dikunci penuh agar semua baris dibandingkan dengan daftar yang sama. 
Cara 
alternatif 
tanpa 
tabel 
terbobot: 
=SUMPRODUCT($B$5:$E$5;B15:E15) 
menghasilkan V yang sama dalam satu formula. 
Output: 
B (V)
C (Peringkat)
25 (Laptop A)
0,904
2
26 (Laptop B)
0,931
1
27 (Laptop C)
0,876
3
 
6 Praktik Mandiri 
Soal akan diberikan oleh Asisten Dosen pada saat praktikum berlangsung. 
Kasus: Seorang mahasiswa baru memilih tempat kos terbaik di sekitar kampus. Terdapat 4 
pilihan kos (alternatif): K1 Kos Melati, K2 Kos Mawar, K3 Kos Anggrek, dan K4 Kos Dahlia. 
Penilaian memakai 5 kriteria dengan bobot sebagai berikut. 
Kriteria
Keterangan
Bobot (persen)
C1 Harga sewa
biaya sewa per bulan, juta rupiah
30
C2 Jarak ke kampus
jarak tempuh, kilometer
25
C3 Luas kamar
luas kamar, meter persegi
15
C4 Fasilitas
skor kelengkapan 1 sampai 5 (5 paling lengkap)
20
C5 Kebisingan
tingkat kebisingan 1 sampai 5 (5 paling bising)
10
 
Data kos: 
Alternatif
C1 Harga (juta)
C2 Jarak (km)
C3 Luas (m2)
C4 Fasilitas
C5 Kebisingan
K1 Kos Melati
0,9
1,5
9
3
2
K2 Kos Mawar
1,2
0,5
12
4
4
K3 Kos Anggrek
0,8
2,0
8
2
1

<!-- page 6 -->
42 
Alternatif
C1 Harga (juta)
C2 Jarak (km)
C3 Luas (m2)
C4 Fasilitas
C5 Kebisingan
K4 Kos Dahlia
1,5
0,8
15
5
3
 
6.1 Siapkan sheet dan jenis kriteria. Buat workbook SAW_Kos_NIM.xlsx dengan sheet 
SAW. Isi baris Kriteria, Jenis, dan Bobot. Tentukan jenis C1 sampai C5 (Cost atau Benefit) 
dengan pertanyaan uji, perhatikan khusus C4 dan C5 yang sama-sama berskala 1 sampai 5. 
Batasi isian sel Jenis dengan Data Validation (List: Cost;Benefit). 
6.2 Bobot. Isi bobot sebagai desimal (bukan persen) pada baris Bobot. Tambahkan sel total 
bobot dengan SUM dan sel pemeriksa dengan IF yang menampilkan "Bobot valid" bila total 
sama dengan 1 dan "Periksa bobot" bila tidak. 
6.3 Matriks keputusan. Ketik data kos (4 baris x 5 kolom) pada sheet SAW. 
6.4 Nilai pembanding. Buat satu baris nilai pembanding dengan satu formula yang disalin 
ke seluruh kriteria: minimum untuk Cost dan maksimum untuk Benefit, dengan jenis dibaca 
otomatis dari baris Jenis (gunakan IF, MIN, MAX). 
6.5 Normalisasi. Buat matriks normalisasi R (4 x 5) dengan satu formula yang disalin ke 
seluruh blok, sehingga Cost dan Benefit ditangani otomatis oleh IF. Gunakan tanda $ yang 
tepat agar hasil salinan benar. 
6.6 Nilai terbobot dan nilai preferensi. Buat tabel nilai terbobot (bobot x r) dengan satu 
formula yang disalin, lalu hitung V1 sampai V4 dengan SUM per baris. Sebagai pemeriksa, 
hitung V yang sama dengan SUMPRODUCT pada kolom lain dan pastikan kedua hasil identik. 
6.7 Peringkat dan rekomendasi. Hitung peringkat dengan RANK, lalu tampilkan nama 
alternatif terbaik pada satu sel dengan INDEX dan MATCH. Tulis kos yang direkomendasikan 
dan satu kalimat alasan berdasarkan kriteria yang paling menentukan. 
 
 
7. Tugas Praktikum/Soal Modul 
Tugas praktikum akan diberikan di Lab pada saat praktikum dilaksanakan.
