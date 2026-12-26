---
source: moodle-prac.labsi.web.id/course-107/modul-3-metode-saw-simple-additive-weighting-file-Modul_203.pdf
type: modul
course_id: 107
title: modul-3-metode-saw-simple-additive-weighting-file-Modul_203
pages: 8
---

# modul-3-metode-saw-simple-additive-weighting-file-Modul_203

<!-- page 1 -->
29 
 
Modul Praktikum 3: Perhitungan Metode SAW (Simple Additive Weighting) 
1. Deskripsi 
Modul ini membahas Simple Additive Weighting (SAW), metode penjumlahan terbobot 
yang sederhana. Praktikan belajar membedakan kriteria Benefit dan Cost, menyusun 
matriks keputusan, menormalisasi nilai, menghitung nilai preferensi akhir, dan 
meranking alternatif. 
2. Syarat Kompetensi 
1. Memahami rumus rumus yang digunakan 
2. Memahami perbedaan data kriteria dengan data alternatif 
3. Memahami perbedaan benefit dengan cost 
 
3. Standar Kompetensi 
1. Mahasiswa mampu melakukan perhitungan Menggunakan metode SAW pada suatu 
studi kasus 
4 Dasar Teori 
Metode Simple Additive Weighting (SAW) adalah salah satu metode dalam Multiple 
Attribute Decision Making (MADM) yang digunakan untuk membantu pengambilan 
keputusan ketika terdapat banyak alternatif dan kriteria. 
 
Metode ini disebut juga metode penjumlahan terbobot, karena nilai akhir dari setiap 
alternatif diperoleh dengan menjumlahkan nilai setiap kriteria yang sudah 
dinormalisasi dan dikalikan dengan bobot kepentingannya. 
 
Karakteristik utama SAW 
a. Digunakan Ketika ada banyak alternatif yang perlu dibandingkan 
b. Membutuhkan kriteria penilaian yang jelas 
c. Setiap kriteria dapat berupa benefit (semakin besar semakin baik) cost (semakin 
kecil semakin baik) 
d. Bobot dari setiap kriteria ditentukan berdasarkan tingkat kepentingan (jumlah 
bobot harus = 1)

<!-- page 2 -->
30 
5 Praktik Tertuntun 
Metode Simple Additive Weighting (SAW) digunakan untuk mencari alternatif terbaik 
dengan menjumlahkan nilai terbobot dari setiap kriteria. 
Langkah-langkahnya adalah: 
1. Menentukan Alternatif dan Kriteria 
a. Alternatif (Ai): pilihan yang akan diputuskan (misalnya kandidat pegawai, produk, 
mahasiswa). 
b. Kriteria (Cj): aspek penilaian (misalnya harga, kualitas, pengalaman). 
c. Setiap kriteria dibagi menjadi dua jenis: 
 Benefit (keuntungan): semakin besar nilainya semakin baik. 
 Cost (biaya): semakin kecil nilainya semakin baik. 
Cara menentukan jenis kriteria (Cost atau Benefit). Jenis kriteria ditentukan dari makna 
kriteria bagi pengambil keputusan, bukan dari besar kecilnya angka. Lakukan empat 
langkah berikut untuk setiap kriteria. 
1) Tuliskan arti kriteria dan satuannya (misalnya Harga dalam juta rupiah, Baterai 
dalam jam). 
2) Ajukan pertanyaan uji: "Jika nilai pada kriteria ini semakin besar, apakah alternatif 
tersebut semakin diinginkan?" 
3) Tentukan jenisnya berdasarkan jawaban. 
4) Catat jenis kriteria beserta alasannya, karena jenis ini menentukan rumus 
normalisasi pada Langkah 4. 
Contoh penentuan jenis kriteria: 
Kriteria 
Nilai makin besar, apakah makin 
diinginkan? 
Jenis 
Harga
Tidak, pembeli mencari yang lebih murah
Cost
Biaya perawatan
Tidak, makin murah makin baik
Cost
Jarak ke kampus 
Tidak, makin dekat makin baik 
Cost 
Waktu pengiriman 
Tidak, makin cepat (angka makin kecil) makin 
baik 
Cost 
Jumlah cacat produk 
Tidak, makin sedikit makin baik 
Cost 
Jawaban pertanyaan uji 
Jenis 
kriteria 
Arti 
Rumus 
normalisasi 
Ya, nilai besar lebih diinginkan 
Benefit 
makin besar 
makin baik 
r = x / nilai 
maksimum 
Tidak, nilai kecil lebih 
diinginkan
Cost 
makin kecil makin 
baik
r = nilai minimum 
/ x

<!-- page 3 -->
31 
Kriteria 
Nilai makin besar, apakah makin 
diinginkan? 
Jenis 
Kualitas (skor) 
Ya, skor tinggi lebih baik 
Benefit
Daya tahan baterai (jam) 
Ya, makin lama makin baik 
Benefit
Rating konsumen 
Ya, rating tinggi lebih baik 
Benefit
Masa garansi (bulan) 
Ya, makin lama makin baik 
Benefit
Pengalaman kerja (tahun)
Ya, makin banyak makin baik
Benefit
 
2. Menentukan Bobot (wj) 
Bobot diberikan untuk tiap kriteria sesuai tingkat kepentingannya. 
a. Bobot biasanya dalam bentuk persen atau pecahan desimal. 
b. Jumlah seluruh bobot = 1. 
Contoh: 
 C1 = 0,35 
 C2 = 0,25 
 C3 = 0,20 
 C4 = 0,20 
3. Menyusun Matriks Keputusan (X) 
Matriks ini berisi nilai alternatif terhadap masing-masing kriteria: 
 
C1 
C2 
... 
Cn 
A1 
x11 
x12 
... 
x1n 
A2 
x21 
x22 
... 
x2n 
... 
... 
... 
... 
... 
Am
xm1
xm2
...
xmn
 
Keterangan:

<!-- page 4 -->
32 
4. Normalisasi Matriks Keputusan 
Agar nilai kriteria bisa dibandingkan dalam satu skala (0–1). 
  
Hasilnya adalah matriks normalisasi R. 
5. Menghitung Nilai Preferensi (Vi) 
Nilai akhir diperoleh dari penjumlahan terbobot: 
  
 
 
6. Menentukan Peringkat Alternatif 
a. Setelah semua nilai Vi dihitung, alternatif diurutkan dari nilai terbesar ke  terkecil. 
b. Alternatif dengan nilai terbesar dianggap sebagai alternatif terbaik sesuai kriteria 
dan bobot yang ditentukan. 
Contoh soal : 
Sebuah toko online ingin memilih produk terbaik untuk dipromosikan di iklan utama. 
Ada 3 produk (alternatif): 
 A1 = Laptop A 
 A2 = Laptop B 
 A3 = Laptop C 
Toko menilai berdasarkan 4 kriteria: 
 C1 = Harga 
 C2 = Kualitas  
 C3 = Daya Tahan Baterai

<!-- page 5 -->
33 
 C4 = Rating Konsumen 
Bobot Kriteria 
 C1 = 0,30 
 C2 = 0,25 
 C3 = 0,20 
 C4 = 0,25 
 Total = 1 
 Data produk: 
Alternatif 
C1 (Harga, 
juta) 
C2 (Kualitas, 
skala 1 - 100)
C3 (Baterai, 
jam) 
C4 (Rating, 
skala 1 
sampai 5) 
A1 Laptop A 
8 
85 
6 
4,5 
A2 Laptop B 
7 
80 
7 
4,0 
A3 Laptop C 
9 
90 
5 
4,8 
JAWABAN 
Langkah 1: Tentukan Alternatif dan Kriteria 
• Alternatif: Laptop A, B, C 
• Kriteria: Harga, Kualitas, Baterai, Rating. 
Tentukan jenis setiap kriteria dengan pertanyaan uji "Jika nilainya makin besar, apakah 
laptop makin diinginkan oleh toko dan pembeli?" 
Kriteria
Arti dan satuan 
Nilai makin besar, apakah makin 
diinginkan? 
Jenis 
C1 
Harga 
biaya yang dibayar, juta 
rupiah 
Tidak. Harga lebih murah lebih 
diinginkan 
Cost 
C2 
Kualitas 
skor mutu 1 sampai 100 
Ya. Skor tinggi berarti mutu lebih 
baik 
Benefit
C3 
Baterai 
lama pemakaian, jam 
Ya. Baterai lebih lama lebih 
diinginkan 
Benefit
C4 
Rating 
penilaian konsumen 1 
sampai 5 
Ya. Rating tinggi berarti konsumen 
lebih puas 
Benefit
Hasil penentuan: C1 adalah satu-satunya kriteria Cost, sedangkan C2, C3, dan C4 adalah 
Benefit. Penentuan sudah sesuai dengan masalah. 
Langkah 2: Tentukan Bobot 
 C1 = 0,30

<!-- page 6 -->
34 
 C2 = 0,25 
 C3 = 0,20 
 C4 = 0,25 
Pemeriksaan: 0,30 + 0,25 + 0,20 + 0,25 = 1,00. Bobot sudah berjumlah 1. 
Langkah 3: Susun Matriks Keputusan (X) 
 
C1 (Harga) 
C2 
(Kualitas)
C3 (Baterai) 
C4 (Rating) 
A1 
8 
85 
6 
4,5 
A2 
7 
80 
7 
4,0 
A3
9
90
5
4,8
Matriks X berukuran 3 baris (alternatif) x 4 kolom (kriteria). 
Langkah 4: Normalisasi Matriks 
 
 
Max kualitas = 90, Max baterai = 7, Max rating = 4.8 
Hasil normalisasi (pembulatan 3 angka di belakang koma): 
Alternatif
rC1 (Harga)
rC2 (Kualitas)
rC3 (Baterai)
rC4 (Rating)
A1 
7/8 = 0,875 
85/90 = 0,944 
6/7 = 0,857 
4,5/4,8 = 0,938 
A2 
7/7 = 1,000 
80/90 = 0,889 
7/7 = 1,000 
4,0/4,8 = 0,833 
A3
7/9 = 0,778
90/90 = 1,000
5/7 = 0,714
4,8/4,8 = 1,000
Normalisasi membuat semua nilai berada pada skala 0–1. . Pada kolom C1 (Cost), 
pembilangnya selalu nilai minimum (7), sedangkan pada kolom benefit, penyebutnya 
selalu nilai maksimum. 
Langkah 5: Hitung Nilai Preferensi (Vi)

<!-- page 7 -->
35 
1. A1 Laptop A: 
 = (0.30×0.875) + (0.25×0.944) + (0.20×0.857) + (0.25×0.938) 
 = 0.262 + 0.236 + 0.171 + 0.235 = 0.904 
2. A2 Laptop B: 
 = (0.30×1.000) + (0.25×0.889) + (0.20×1.000) + (0.25×0.833) 
 = 0.300 + 0.222 + 0.200 + 0.208 = 0.930 
3. A3 Laptop C: 
 = (0.30×0.778) + (0.25×1.000) + (0.20×0.714) + (0.25×1.000) 
 = 0.233 + 0.250 + 0.143 + 0.250 = 0.876 
Langkah 6: Tentukan Ranking 
Alternatif 
Nilai Vi 
Ranking 
A2 Laptop B 
0,930 
1 
A1 Laptop A 
0,904 
2 
A3 Laptop C 
0,876 
3 
Alternatif terbaik adalah Laptop B (A2). 
Berdasarkan metode SAW, produk yang dipilih untuk dipromosikan adalah Laptop B 
karena memiliki nilai preferensi tertinggi (0.930). 
 
6 Praktik Mandiri 
Gunakan urutan langkah pada Praktik Tertuntun: tentukan jenis kriteria, bobot, matriks 
keputusan, normalisasi, nilai preferensi, dan peringkat. Pembulatan 3 angka di belakang 
koma. 
Kasus: Seorang mahasiswa baru memilih tempat kos terbaik di sekitar kampus. 
Terdapat 4 pilihan kos (alternatif): K1 Kos Melati, K2 Kos Mawar, K3 Kos Anggrek, dan 
K4 Kos Dahlia. Penilaian memakai 5 kriteria dengan bobot kepentingan dalam persen 
sebagai berikut. 
Kriteria 
Keterangan 
Bobot 
(persen) 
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
skor kelengkapan 1 sampai 5 (5 paling 
lengkap) 
20 
C5 Kebisingan
tingkat kebisingan 1 sampai 5 (5 paling bising)
10

<!-- page 8 -->
36 
Data kos: 
Alternatif 
C1 Harga 
(juta) 
C2 Jarak 
(km) 
C3 Luas 
(m2) 
C4 
Fasilitas 
C5 
Kebisingan 
K1 Kos 
Melati 
0,9 
1,5 
9 
3 
2 
K2 Kos 
Mawar 
1,2 
0,5 
12 
4 
4 
K3 Kos 
Anggrek 
0,8 
2,0 
8 
2 
1 
K4 Kos 
Dahlia 
1,5 
0,8 
15 
5 
3 
 
6.1 Tentukan jenis kriteria. Untuk setiap kriteria C1 sampai C5, tuliskan arti dan 
satuannya, jawaban pertanyaan uji ("jika nilainya makin besar, apakah kos makin 
diinginkan?"), jenis kriteria (Cost atau Benefit), dan alasannya dalam satu kalimat. 
Perhatikan khusus C4 dan C5 yang sama-sama berskala 1 sampai 5. 
6.2 Ubah dan periksa bobot. Ubah bobot dari persen menjadi pecahan desimal, lalu 
buktikan bahwa totalnya sama dengan 1. 
6.3 Susun matriks keputusan X (4 baris x 5 kolom) dan tuliskan nilai pembanding setiap 
kriteria: nilai minimum untuk kriteria Cost, nilai maksimum untuk kriteria Benefit. 
6.4 Normalisasi. Hitung seluruh nilai matriks normalisasi R dengan menuliskan 
pembagian lengkap pada setiap sel (misalnya min/x atau x/max). Periksa bahwa setiap 
nilai berada antara 0 dan 1 dan setiap kolom memiliki satu nilai 1,000. 
6.5 Nilai preferensi. Kalikan setiap nilai normalisasi dengan bobotnya, lalu jumlahkan 
per alternatif untuk memperoleh V1 sampai V4. Tuliskan perhitungan lengkap seperti 
pada contoh Praktik Tertuntun. 
6.6 Peringkat dan rekomendasi. Urutkan V dari terbesar ke terkecil, lalu tuliskan kos 
yang direkomendasikan beserta alasannya berdasarkan kontribusi kriteria (kriteria 
mana yang paling menentukan kemenangan alternatif terpilih). 
Hasil yang dikumpulkan: lembar perhitungan manual yang memuat 6.1 sampai 6.6 dan 
paragraf rekomendasi. 
 
7. Tugas Praktikum/Soal Modul 
“Tugas praktikum akan diberikan di Lab pada saat praktikum dilaksanakan.”
