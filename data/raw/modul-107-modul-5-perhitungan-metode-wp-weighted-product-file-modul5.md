---
source: moodle-prac.labsi.web.id/course-107/modul-5-perhitungan-metode-wp-weighted-product-file-Modul5.pdf
type: modul
course_id: 107
title: modul-5-perhitungan-metode-wp-weighted-product-file-Modul5
pages: 5
---

# modul-5-perhitungan-metode-wp-weighted-product-file-Modul5

<!-- page 1 -->
43 
 
Modul Praktikum 5: Perhitungan Metode WP (Weighted Product) 
       1. Deskripsi 
Modul ini membahas Weighted Product (WP), metode perkalian terbobot. Praktikan belajar 
menormalisasi bobot, menentukan pangkat positif untuk Benefit dan pangkat negatif untuk 
Cost, menghitung vektor S dan vektor V, serta meranking alternatif 
Tool yang diperlukan: 
• Kalkulator ilmiah dengan fungsi pangkat desimal (tombol x^y) 
• Alat tulis dan kertas hitung untuk perhitungan manual 
Aturan penggunaan AI: 
• Praktik Tertuntun: AI boleh dipakai untuk menjelaskan rumus dan konsep. 
• Praktik Mandiri: AI boleh dipakai untuk memverifikasi setelah perhitungan selesai. 
• Tugas Praktikum: AI tidak diperbolehkan. 
 
2. Syarat Kompetensi 
 Memahami SAW, kriteria Benefit dan Cost (Modul 3 dan 4). 
 Memahami sifat pangkat, termasuk pangkat negatif dan pangkat pecahan. 
 Mampu menghitung pangkat desimal dengan kalkulator ilmiah 
3. Standar Kompetensi 
 Memahami rumus rumus yang digunakan 
 Memahami perbedaan data kriteria dengan data alternatif 
 
4 Dasar Teori 
Metode Weighted Product adalah salah satu analisis keputusan multi-kriteria 
(MCDA) yang sangat terkenal atau metode pengambilan keputusan multi-kriteria 
(MCDM). 
Metode Weighted Product (Basyaib, 2006, 139)  merupakan metode pengambilan 
keputusan dengan cara perkalian untuk menghubungkan rating atribut, dimana 
rating setiap atribut harus dipangkatkan dulu dengan bobot atribut yang 
bersangkutan

<!-- page 2 -->
44 
5 Praktik Tertuntun 
Kasus : ada 3 restoran yang akan menjadi alternatif pilihan yaitu : 
Kode
Alternatif
R1
Made's Warung
R2
Warisan Restaurant & Bar
R3
Gabah Restaurant & Bar
Kriteria yang digunakan sebagai acuan dalam pemilihan restoran ada 5 yaitu : 
Kode
Kriteria
Keterangan nilai
C1
Kualitas Makanan
skor 0 sampai 100
C2
Harga Makanan
rupiah
C3
Pelayanan
skor 0 sampai 100
C4
Suasana
skor 0 sampai 100
C5
Jarak
meter
 
Pengambil keputusan memberikan bobot preferensi sebagai: 
W = (5, 3, 4, 4, 2)  
Dan nilai-nilai kriteria dari setiap alternative restoran akan disajikan dalam bentuk 
tabel dan diberi nilai secara acak sebagai berikut: 
Tabel 1. Data nilai awal 
 
Langkah 1 – Tentukan Jenis Kriteria 
Gunakan pertanyaan uji: "jika nilainya makin besar, apakah restoran makin diinginkan?" Ya 
berarti Benefit, tidak berarti Cost. 
Kriteria
Pertanyaan uji
Jenis
Tanda 
pangkat
C1 Kualitas Makanan
Ya, kualitas lebih tinggi lebih diinginkan
Benefit
positif (+)
C2 Harga Makanan
Tidak, harga lebih murah lebih diinginkan
Cost
negatif (-)
C3 Pelayanan
Ya, pelayanan lebih baik lebih diinginkan
Benefit
positif (+)
C4 Suasana
Ya, suasana lebih baik lebih diinginkan
Benefit
positif (+)
C5 Jarak
Tidak, jarak lebih dekat lebih diinginkan
Cost
negatif (-)
Output: Benefit = C1, C3, C4. Cost = C2, C5. 
 
Langkah 2 – Perbaiki Bobot sehingga Jumlahnya 1 
Hitung jumlah bobot awal: 5 + 3 + 4 + 4 + 2 = 18.

<!-- page 3 -->
45 
Bagi setiap bobot dengan 18: 
• w1 = 5 / 18 = 0,2778 
• w2 = 3 / 18 = 0,1667 
• w3 = 4 / 18 = 0,2222 
• w4 = 4 / 18 = 0,2222 
• w5 = 2 / 18 = 0,1111 
Pemeriksaan: 0,2778 + 0,1667 + 0,2222 + 0,2222 + 0,1111 = 1,0000. 
Output: w = (0,2778; 0,1667; 0,2222; 0,2222; 0,1111). 
Tips kalkulator: untuk hasil paling akurat, masukkan pangkat sebagai pecahan, misalnya 5 / 
18, bukan hasil bulatnya. 
Langkah 3 – Hitung Vektor S 
Rumus: Si = (xi1 pangkat w1) x (xi2 pangkat -w2) x (xi3 pangkat w3) x (xi4 pangkat w4) x 
(xi5 pangkat -w5). 
Tanda minus dipasang pada pangkat C2 dan C5 karena keduanya Cost. 
3.1 Tulis bentuk perhitungan setiap restoran 
• S1 = 420,2778 x 66.000-0,1667 x 600,2222 x 750,2222 x 2.355-0,1111 
• S2 = 400,2778 x 58.000-0,1667 x 700,2222 x 650,2222 x 1.800-0,1111 
• S3 = 550,2778 x 72.000-0,1667 x 750,2222 x 800,2222 x 1.500-0,1111 
3.2 Hitung setiap pangkat dengan kalkulator 
Cara menekan kalkulator: 42 [xy] ( 5 / 18 ) = untuk Benefit. Untuk Cost, hitung 
pangkat positif lalu bagi 1 dengannya, atau tekan tanda minus pada pangkat: 66000 [xy] 
( (-) 3 / 18 ) =. 
Alternatif
C1 (+0,2778)
C2 (-0,1667)
C3 (+0,2222)
C4 (+0,2222)
C5 (-0,1111)
R1
420,2778 = 
2,8242
66.000-0,1667 = 
0,1573
600,2222 = 
2,4840
750,2222 = 
2,6102
2.355-0,1111 = 
0,4220
R2
400,2778 = 
2,7862
58.000-0,1667 = 
0,1607
700,2222 = 
2,5705
650,2222 = 
2,5285
1.800-0,1111 = 
0,4348
R3
550,2778 = 
3,0439
72.000-0,1667 = 
0,1550
750,2222 = 
2,6102
800,2222 = 
2,6479
1.500-0,1111 = 
0,4437
 
Pemeriksaan arah pangkat: nilai pangkat negatif selalu kurang dari 1 (kolom C2 dan C5), 
sedangkan pangkat positif dengan x lebih dari 1 selalu lebih dari 1 (kolom C1, C3, C4). 
3.3 Kalikan lima nilai pada setiap baris 
• S1 = 2,8242 x 0,1573 x 2,4840 x 2,6102 x 0,4220 = 1,2156 
• S2 = 2,7862 x 0,1607 x 2,5705 x 2,5285 x 0,4348 = 1,2656 
• S3 = 3,0439 x 0,1550 x 2,6102 x 2,6479 x 0,4437 = 1,4473 
Output: S = (1,2156; 1,2656; 1,4473). 
Hasil kali berulang dapat bergeser 0,0005 karena pembulatan antara. Selisih sebesar itu masih 
wajar.

<!-- page 4 -->
46 
Langkah 4 – Hitung Vektor V (Nilai Preferensi) 
Rumus: Vi = Si / (S1 + S2 + S3). 
4.1 Jumlahkan seluruh S 
S1 + S2 + S3 = 1,2156 + 1,2656 + 1,4473 = 3,9285 
4.2 Bagi setiap S dengan jumlah tersebut 
• V1 = 1,2156 / 3,9285 = 0,3094 
• V2 = 1,2656 / 3,9285 = 0,3222 
• V3 = 1,4473 / 3,9285 = 0,3684 
Pemeriksaan: V1 + V2 + V3 = 0,3094 + 0,3222 + 0,3684 = 1,0000. Jumlah V selalu 1. 
Output: V = (0,3094; 0,3222; 0,3684). 
  
Langkah 5 – Tentukan Peringkat dan Rekomendasi 
Peringkat
Alternatif
S
V
1
R3 Gabah Restaurant & Bar
1,4473
0,3684
2
R2 Warisan Restaurant & Bar
1,2656
0,3222
3
R1 Made's Warung
1,2156
0,3094
 
Nilai V3 paling besar sehingga R3 Gabah Restaurant & Bar menjadi pilihan restoran terbaik 
sesuai bobot pengambil keputusan. 
Analisis kontribusi: R3 unggul pada C1 Kualitas (3,0439 tertinggi), C3 Pelayanan, C4 
Suasana, dan jarak terdekat (C5 = 0,4437 tertinggi). Satu-satunya kelemahan R3 adalah harga 
tertinggi (C2 = 0,1550 terendah), tetapi bobot Harga hanya 0,1667. 
 
6 Praktik Mandiri 
Kasus: Seorang konten kreator memilih smartphone terbaik untuk produksi video. Terdapat 
4 pilihan smartphone (alternatif): P1 Phone Alfa, P2 Phone Beta, P3 Phone Gamma, dan P4 
Phone Delta. Penilaian memakai 5 kriteria. Bobot preferensi pengambil keputusan adalah W 
= (5, 3, 4, 2, 1). 
Kriteria
Keterangan
C1 Harga
harga beli, juta rupiah
C2 Kapasitas baterai
mAh
C3 Kualitas kamera
skor 0 sampai 100
C4 RAM
gigabyte
C5 Tingkat panas
skala 1 sampai 5 (5 paling panas saat dipakai merekam)
 
Data smartphone: 
Alternatif
C1 Harga (juta)
C2 Baterai (mAh)
C3 
Kamera
C4 RAM 
(GB)
C5 
Panas
P1 Phone Alfa
4,5
5.000
80
8
3

<!-- page 5 -->
47 
Alternatif
C1 Harga (juta)
C2 Baterai (mAh)
C3 
Kamera
C4 RAM 
(GB)
C5 
Panas
P2 Phone Beta
3,2
4.500
70
6
2
P3 Phone Gamma
6
5.500
90
12
4
P4 Phone Delta
3,5
5.200
82
8
2
 
6.1 Tentukan jenis kriteria. Untuk setiap kriteria C1 sampai C5, tuliskan jawaban pertanyaan 
uji ("jika nilainya makin besar, apakah smartphone makin diinginkan?"), jenis kriteria (Cost 
atau Benefit), dan tanda pangkatnya. Perhatikan khusus C5 yang berskala 1 sampai 5. 
6.2 Perbaiki bobot. Hitung jumlah W, lalu hitung w1 sampai w5 dengan rumus wj = Wj / 
jumlah W. Buktikan bahwa total wj = 1. 
6.3 Tulis bentuk perhitungan S. Tuliskan rumus S1 sampai S4 lengkap dengan angka dan 
tanda pangkat (positif atau negatif) setiap kriteria. 
6.4 Hitung setiap pangkat. Hitung seluruh nilai xij pangkat wj (20 nilai) dan susun pada satu 
tabel 4 baris x 5 kolom. Periksa arah pangkat: pangkat negatif menghasilkan nilai di bawah 1, 
sedangkan pangkat positif dari x lebih dari 1 menghasilkan nilai di atas 1. 
6.5 Vektor S. Kalikan lima nilai pada setiap baris untuk memperoleh S1 sampai S4. 
6.6 Vektor V dan peringkat. Hitung jumlah S, lalu Vi = Si / jumlah S. Periksa bahwa jumlah 
V = 1. Urutkan V dari terbesar, lalu tuliskan smartphone yang direkomendasikan beserta 
alasan berdasarkan kriteria yang paling menentukan. 
 
7. Tugas Praktikum/Soal Modul 
“Tugas praktikum akan diberikan di Lab pada saat praktikum dilaksanakan.”
