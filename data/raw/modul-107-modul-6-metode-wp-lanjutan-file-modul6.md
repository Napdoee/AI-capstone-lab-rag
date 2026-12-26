---
source: moodle-prac.labsi.web.id/course-107/modul-6-metode-wp-lanjutan-file-Modul6.pdf
type: modul
course_id: 107
title: modul-6-metode-wp-lanjutan-file-Modul6
pages: 6
---

# modul-6-metode-wp-lanjutan-file-Modul6

<!-- page 1 -->
48 
 
Modul Praktikum 6: Metode WP Lanjutan 
1. Deskripsi 
Modul ini akan menjelaskan tentang cara perhitungan dengan metode WP menggunakan 
Microsoft Excel. 
2. Syarat Kompetensi 
 
Memahami rumus rumus yang digunakan 
 
Memahami perbedaan data kriteria dengan data alternatif 
3. Standar Kompetensi 
 
Mahasiswa mampu melakukan perhitungan pada suatu studi kasus menggunakan metode 
WP 
4. Dasar Teori 
Metode Weighted Product adalah salah satu analisis keputusan multi-kriteria (MCDA) yang 
sangat terkenal atau metode pengambilan keputusan multi-kriteria (MCDM). 
Metode Weighted Product (Basyaib, 2006, 139)  merupakan metode pengambilan keputusan 
dengan cara perkalian untuk menghubungkan rating atribut, dimana rating setiap atribut harus 
dipangkatkan dulu dengan bobot atribut yang bersangkutan. 
Metode WP dapat membantu dalam mengambil keputusan akan tetapi perhitungan dengan 
menggunakan metode weighted product ini hanya menghasilkan nilai terbesar yang akan 
terpilih sebagai alternatif yang terbaik. 
Kelebihan Weighted Product (WP) 
Adapun kelebihan yang terdapat pada metode Weighted Product sebagai berikut. 
a. Lebih mudah dipahami dibandingkan dengan AHP ataupun ANP tapi lebih sulit daripada 
SAW. 
b. Lebih sederhada dibandingkan dengan beberapa metode lainnya. 
c. Tidak terlalu komplek dalam segi perhitungannya. 
Kekurangan Weighted Product (WP) 
a. Weighted Product (wp) juga memiliki kekurangan seperti berikut. 
b. Metode ini hanya untuk digunakan pada proses nilai yang memiliki nilai rentang. 
c. Dibandingkan dengan metode SPK lainya, metode ini belum seakurat dengan metode 
pengambilan keputusan dengan ketidakpastian.

<!-- page 2 -->
49 
5. Praktik Tertuntun 
Kasus: Sama dengan Praktik Tertuntun Modul 5 (perhitungan manual). Tiga restoran menjadi 
alternatif: R1 Made's Warung, R2 Warisan Restaurant & Bar, R3 Gabah Restaurant & Bar. 
Lima kriteria: C1 Kualitas Makanan (Benefit), C2 Harga Makanan (Cost), C3 Pelayanan 
(Benefit), C4 Suasana (Benefit), C5 Jarak (Cost). Bobot preferensi W = (5, 3, 4, 4, 2). 
Pemetaan langkah manual ke formula Excel: 
Langkah WP
Manual (Modul 5)
Formula Excel
Jumlah bobot
jumlah W
=SUM(B5:F5)
Perbaikan bobot
wj = Wj / jumlah W
=B5/$G$5
Tanda pangkat
Cost negatif, Benefit positif
=IF(B$4="Cost";-B6;B6)
Nilai pangkat
xij pangkat wj
=B10^B$7
Vektor S
hasil kali lima nilai pangkat
=PRODUCT(B15:F15)
Vektor V
Si / jumlah S
=B21/SUM($B$21:$B$23)
Peringkat
urut dari V terbesar
=RANK(C21;$C$21:$C$23;0)
Alternatif terbaik
V peringkat 1
=INDEX(A21:A23;MATCH(1;D21:D23;0))
 
 
 
Langkah 1 – Siapkan Workbook dan Label Sheet 
1. Buat workbook baru, simpan dengan nama WP_Restoran.xlsx. 
2. Ubah nama sheet pertama menjadi WP. 
3. Isi label berikut. 
Sel
Isi
A1
Perhitungan WP: Pemilihan Restoran
A3
Kriteria
B3:F3
Kualitas, Harga, Pelayanan, Suasana, Jarak
A4
Jenis
A5
Bobot awal (W)
G3
Jumlah
A6
Bobot (wj)
A7
Pangkat
A9
Matriks keputusan (X)
B9:F9
Kualitas, Harga, Pelayanan, Suasana, Jarak
A10:A12
R1 Made's Warung, R2 Warisan Restaurant & Bar, R3 Gabah Restaurant & Bar
A14
Nilai pangkat (x pangkat wj)
B14:F14
Kualitas, Harga, Pelayanan, Suasana, Jarak
A15:A17
R1, R2, R3 (nama sama dengan A10:A12)
A20
Hasil akhir
B20
S
C20
V
D20
Peringkat

<!-- page 3 -->
50 
Sel
Isi
E20
S (cek)
A21:A23
R1, R2, R3 (nama sama dengan A10:A12)
A25
Alternatif terbaik
 
Output: kerangka tabel berisi label saja, belum ada angka. 
Langkah 2 – Isi Jenis Kriteria dan Bobot Awal 
Jenis kriteria ditentukan dengan pertanyaan uji pada Modul 5: "jika nilai makin besar, apakah 
makin diinginkan?" Ya berarti Benefit, tidak berarti Cost. 
Sel
B4
C4
D4
E4
F4
Jenis
Benefit
Cost
Benefit
Benefit
Cost
Alasan
kualitas tinggi lebih 
baik
harga murah 
lebih baik
pelayanan baik 
lebih baik
suasana baik 
lebih baik
jarak dekat 
lebih baik
 
Penulisan harus tepat Cost atau Benefit (tanpa spasi tambahan) karena formula 
membandingkan teks tersebut. Agar tidak salah ketik, pilih B4:F4, klik Data, Data Validation, 
pilih Allow: List, lalu isi Source: Cost;Benefit. 
Isi bobot awal pada B5:F5. 
Sel
B5
C5
D5
E5
F5
W
5
3
4
4
2
 
Output: B4:F4 berisi Benefit, Cost, Benefit, Benefit, Cost, dan B5:F5 berisi 5, 3, 4, 4, 2. 
Langkah 3 – Perbaiki Bobot (wj) 
Rumus manual: wj = Wj / jumlah W. 
1. Di G5 ketik =SUM(B5:F5). 
2. Di B6 ketik =B5/$G$5. 
3. Salin B6 ke C6:F6. 
4. Di G6 ketik =SUM(B6:F6). 
5. Di H6 ketik =IF(ROUND(G6;4)=1;"Bobot valid";"Periksa bobot"). 
Penjelasan $: $G$5 dikunci penuh karena jumlah W selalu berasal dari satu sel yang sama, 
sedangkan B5 dibiarkan bergeser mengikuti kolom. 
Output: 
Sel
B6
C6
D6
E6
F6
G5
G6
H6
Nilai
0,2778
0,1667
0,2222
0,2222
0,1111
18
1
Bobot valid
 
Sama dengan Langkah 2 Modul 5. Atur tampilan B6:F6 menjadi 4 angka desimal (Home, 
Increase Decimal).

<!-- page 4 -->
51 
Langkah 4 – Tentukan Tanda Pangkat Otomatis 
Rumus manual: Benefit memakai pangkat positif, Cost memakai pangkat negatif. 
1. Di B7 ketik =IF(B$4="Cost";-B6;B6). 
2. Salin B7 ke C7:F7. 
Penjelasan: bila jenis pada baris 4 adalah Cost, Excel mengambil bobot dengan tanda minus. 
Bila bukan, bobot dipakai apa adanya. Tanda $ pada B$4 mengunci baris 4 agar jenis kriteria 
selalu dibaca dari baris tersebut. 
Output: 
Sel
B7
C7
D7
E7
F7
Pangkat
0,2778
-0,1667
0,2222
0,2222
-0,1111
 
Pemeriksaan: hanya C7 dan F7 yang bertanda minus (kriteria Cost). 
Langkah 5 – Isi Matriks Keputusan (X) 
Ketik angka asli pada B10:F12 (ketik 66000, bukan 66.000; titik ribuan tidak perlu 
diketik). 
B (Kualitas)
C (Harga)
D (Pelayanan)
E (Suasana)
F (Jarak, m)
10 (R1)
42
66000
60
75
2355
11 (R2)
40
58000
70
65
1800
12 (R3)
55
72000
75
80
1500
 
Output: matriks X sama dengan Tabel 1 pada Modul 5 (3 baris x 5 kolom). Berbeda dengan 
SAW, WP tidak memerlukan baris nilai pembanding dan tidak ada matriks normalisasi. 
Langkah 6 – Hitung Nilai Pangkat 
Rumus manual: xij pangkat wj (dengan tanda dari Langkah 4). 
1. Di B15 ketik =B10^B$7. 
2. Salin B15 ke seluruh blok B15:F17 (tarik ke kanan, lalu ke bawah). 
Penjelasan: B10 bergeser mengikuti alternatif dan kriteria, sedangkan B$7 mengunci baris 
pangkat agar setiap kolom memakai pangkat kriterianya sendiri. Satu rumus yang sama 
berlaku untuk Cost maupun Benefit karena tanda sudah ada pada baris 7. 
Output: 
B (Kualitas)
C (Harga)
D (Pelayanan)
E (Suasana)
F (Jarak)
15 (R1)
2,8242
0,1573
2,4840
2,6102
0,4220
16 (R2)
2,7862
0,1607
2,5705
2,5285
0,4348
17 (R3)
3,0439
0,1550
2,6102
2,6479
0,4437
 
Pemeriksaan: kolom C dan F (Cost) bernilai di bawah 1, sedangkan kolom B, D, dan E 
(Benefit) bernilai di atas 1.

<!-- page 5 -->
52 
Langkah 7 – Hitung Vektor S 
Rumus manual: Si = hasil kali kelima nilai pangkat. 
1. Di B21 ketik =PRODUCT(B15:F15). 
2. Salin B21 ke B22:B23. 
Cara pemeriksa: di E21 ketik =EXP(SUMPRODUCT(LN(B10:F10);$B$7:$F$7)), 
salin ke E22:E23. Rumus ini menghitung S dari data asli dengan sifat logaritma dan harus 
identik dengan kolom B. 
Output: 
B (S)
E (S cek)
21 (R1)
1,2156
1,2156
22 (R2)
1,2656
1,2656
23 (R3)
1,4473
1,4473
 
Langkah 8 – Hitung Vektor V, Peringkat, dan Alternatif Terbaik 
1. Di C21 ketik =B21/SUM($B$21:$B$23), salin ke C22:C23. 
2. Di D21 ketik =RANK(C21;$C$21:$C$23;0), salin ke D22:D23. 
3. Di C24 ketik =SUM(C21:C23) sebagai pemeriksa jumlah V. 
4. Di B25 ketik =INDEX(A21:A23;MATCH(1;D21:D23;0)). 
Penjelasan: $B$21:$B$23 dikunci penuh agar setiap baris dibagi dengan jumlah S yang 
sama. Angka 0 pada RANK berarti peringkat dari nilai terbesar. 
Output: 
C (V)
D (Peringkat)
21 (R1)
0,3094
3
22 (R2)
0,3222
2
23 (R3)
0,3684
1
 
C24 bernilai 1 dan B25 menampilkan R3 Gabah Restaurant & Bar. 
 
6. Praktik Mandiri 
Kasus: Sebuah usaha jasa antar barang memilih mobil bekas terbaik untuk dibeli sebagai 
armada baru. Terdapat 4 pilihan mobil (alternatif): M1 Mobil Sigma, M2 Mobil Tera, M3 
Mobil Vega, dan M4 Mobil Orion. Penilaian memakai 5 kriteria. Bobot preferensi pemilik 
usaha adalah W = (5, 3, 2, 4, 2). 
Kriteria
Keterangan
C1 Harga
harga beli, juta rupiah
C2 Efisiensi BBM
kilometer per liter
C3 Kapasitas bagasi
liter
C4 Usia kendaraan
tahun
C5 Riwayat kerusakan
skala 1 sampai 5 (5 paling sering rusak)

<!-- page 6 -->
53 
 
Data mobil: 
Alternatif
C1 Harga 
(juta)
C2 BBM 
(km/liter)
C3 Bagasi 
(liter)
C4 Usia 
(tahun)
C5 Riwayat 
kerusakan
M1 Mobil 
Sigma
200
14
410
6
3
M2 Mobil 
Tera
150
12
380
8
2
M3 Mobil 
Vega
220
16
450
3
4
M4 Mobil 
Orion
170
15
400
5
1
 
6.1 Siapkan sheet dan jenis kriteria. Buat workbook WP_Mobil_NIM.xlsx dengan sheet 
WP. Isi baris Kriteria, Jenis, dan Bobot awal. Tentukan jenis C1 sampai C5 (Cost atau Benefit) 
dengan pertanyaan uji ("jika nilainya makin besar, apakah mobil makin diinginkan?"), 
perhatikan khusus C4 dan C5. Batasi isian sel Jenis dengan Data Validation (List: 
Cost;Benefit). 
6.2 Perbaikan bobot. Hitung jumlah W dengan SUM, lalu hitung wj dengan satu formula yang 
disalin (wj = Wj / jumlah W). Tambahkan sel jumlah wj dan sel pemeriksa dengan IF yang 
menampilkan "Bobot valid" bila jumlah wj sama dengan 1 dan "Periksa bobot" bila tidak. 
6.3 Tanda pangkat. Buat baris Pangkat dengan satu formula yang disalin ke seluruh kriteria, 
sehingga bobot bernilai negatif untuk Cost dan positif untuk Benefit, dengan jenis dibaca 
otomatis dari baris Jenis (gunakan IF). 
6.4 Matriks keputusan. Ketik data mobil (4 baris x 5 kolom) pada sheet WP. Ketik angka 
tanpa titik ribuan (misalnya 410). 
6.5 Nilai pangkat. Buat tabel nilai pangkat (4 x 5) dengan satu formula yang disalin ke 
seluruh blok. Gunakan tanda $ yang tepat agar hasil salinan benar. 
6.6 Vektor S dan V. Hitung S dengan PRODUCT per baris, lalu V dengan S dibagi jumlah 
seluruh 
S. 
Sebagai 
pemeriksa, 
hitung 
S 
yang 
sama 
dengan 
EXP(SUMPRODUCT(LN(...);...)) pada kolom lain dan pastikan identik. Tambahkan 
sel pemeriksa jumlah V (harus 1). 
6.7 Peringkat dan rekomendasi. Hitung peringkat dengan RANK, lalu tampilkan nama mobil 
terbaik pada satu sel dengan INDEX dan MATCH. Tulis mobil yang direkomendasikan dan 
satu kalimat alasan berdasarkan kriteria yang paling menentukan. 
 
7. Tugas Praktikum/Soal Modul 
“Tugas praktikum akan diberikan di Lab pada saat praktikum dilaksanakan.”
