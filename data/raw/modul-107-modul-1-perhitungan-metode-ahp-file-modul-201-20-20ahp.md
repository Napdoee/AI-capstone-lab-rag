---
source: moodle-prac.labsi.web.id/course-107/modul-1-perhitungan-metode-ahp-file-Modul_201_20-_20AHP.pdf
type: modul
course_id: 107
title: modul-1-perhitungan-metode-ahp-file-Modul_201_20-_20AHP
pages: 11
---

# modul-1-perhitungan-metode-ahp-file-Modul_201_20-_20AHP

<!-- page 1 -->
6 
 
Modul Praktikum 1: Perhitungan Metode AHP  
1. Deskripsi 
Modul ini memperkenalkan Sistem Pendukung Keputusan (SPK) sebagai konteks, kemudian 
membahas Analytic Hierarchy Process (AHP) secara menyeluruh: penyusunan hierarki, 
penilaian perbandingan berpasangan dengan skala Saaty, normalisasi matriks, penentuan 
vektor prioritas, pengujian konsistensi (CI dan CR), serta sintesis prioritas global untuk 
menentukan alternatif terbaik. Seluruh perhitungan dilakukan secara manual. 
Tool yang diperlukan: 
• Kalkulator ilmiah 
• Alat tulis untuk perhitungan manual 
Aturan penggunaan AI: 
• Praktik Tertuntun: AI boleh dipakai untuk menjelaskan konsep AHP, skala Saaty, dan 
rumus. Perhitungan wajib dilakukan sendiri. 
• Praktik Mandiri: AI boleh dipakai untuk memeriksa hasil setelah perhitungan manual 
selesai. 
• Tugas Praktikum: AI tidak diperbolehkan. 
 
2. Syarat Kompetensi 
Sebelum mengikuti modul ini, praktikan harus memiliki: 
• Kemampuan aritmetika pecahan dan desimal, termasuk pembulatan. 
• Pemahaman dasar operasi matriks, khususnya perkalian matriks dengan vektor kolom. 
• Pemahaman dasar istilah kriteria dan alternatif dalam pengambilan keputusan. 
 
3. Standar Kompetensi 
Setelah menyelesaikan modul ini, praktikan mampu: 
• Menjelaskan pengertian SPK, masalah semi-terstruktur, dan posisi AHP di antara 
metode pengambilan keputusan multikriteria. 
• Menyusun hierarki keputusan (tujuan, kriteria, alternatif) dari sebuah kasus. 
• Mengisi matriks perbandingan berpasangan dengan skala Saaty dan menerapkan sifat 
resiprokal. 
• Menghitung normalisasi matriks, vektor prioritas, λ maks, CI, dan CR secara manual. 
• Menentukan konsistensi matriks berdasarkan CR dan menggunakan nilai RI yang 
sesuai. 
• Menghitung bobot global alternatif dan menentukan alternatif terbaik.

<!-- page 2 -->
7 
 
4. Dasar Teori  
a. Sistem 
Pendukung 
Keputusan 
(SPK) 
dan 
Masalah 
Semi-Terstruktur 
Sistem Pendukung Keputusan (SPK), dalam bahasa Inggris Decision Support System 
(DSS), adalah bagian dari sistem informasi berbasis komputer, termasuk sistem berbasis 
pengetahuan, yang dipakai untuk mendukung pengambilan keputusan dalam suatu 
organisasi. Sistem ini tidak menggantikan pengambil keputusan, tetapi memberi 
pertimbangan berupa informasi, perhitungan, dan usulan sehingga keputusan yang diambil 
lebihterarah. 
Secara umum, SPK adalah sistem yang mampu memberikan kemampuan pemecahan 
masalah dan pengkomunikasian untuk masalah semi-terstruktur. Secara khusus, SPK 
adalah sistem yang mendukung kerja seorang manajer atau sekelompok manajer dalam 
memecahkan masalah semi-terstruktur dengan memberikan informasi atau usulan menuju 
keputusantertentu. 
Masalah dibedakan menjadi tiga jenis: 
1) Terstruktur: prosedur penyelesaiannya jelas dan dapat diprogram, misalnya 
menghitung gaji. 
2) Tidak terstruktur: tidak ada prosedur baku dan bergantung penuh pada penilaian 
pengambil keputusan. 
3) Semi-terstruktur: sebagian bagian dapat dihitung secara sistematis, sebagian lain 
memerlukan pertimbangan subjektif. Pada jenis inilah SPK paling bermanfaat, 
misalnya memilih pemasok, lokasi, atau produk dengan beberapa pertimbangan yang 
saling bertentangan. 
Organisasi membutuhkan SPK ketika keputusan melibatkan banyak kriteria, data yang 
cukup besar, kebutuhan konsistensi penilaian, serta tuntutan agar alasan keputusan dapat 
dijelaskan dan dipertanggungjawabkan 
b. Pengambilan Keputusan Multikriteria (MCDM/MADM) 
Banyak keputusan tidak dapat dinilai dari satu ukuran saja. Memilih laptop, misalnya, 
melibatkan harga, kinerja, bobot, dan daya tahan baterai yang saling bertentangan. 
Pendekatan yang menangani kondisi ini disebut Multi-Criteria Decision Making (MCDM). 
Bila alternatifnya berjumlah terbatas dan sudah diketahui, pendekatannya disebut Multi-
Attribute Decision Making (MADM). Tiga metode yang dipelajari di praktikum ini, yaitu 
AHP, SAW, dan WP, semuanya termasuk kelompok ini. 
Komponen umum MADM adalah: 
• Tujuan (goal): hal yang ingin dicapai atau diputuskan. 
• Kriteria: ukuran penilaian yang dipakai. 
• Alternatif: pilihan yang dibandingkan. 
• Bobot: tingkat kepentingan relatif tiap kriteria. 
• Nilai preferensi: hasil akhir yang dipakai untuk meranking alternatif. 
AHP berbeda dari SAW dan WP pada cara memperoleh bobot dan nilai. AHP menurunkan 
bobot dari penilaian perbandingan berpasangan yang diuji konsistensinya, sedangkan SAW 
dan WP umumnya menerima bobot yang sudah ditetapkan dan data numerik alternatif 
secara langsung. 
c. Latar Belakang dan Prinsip AHP 
AHP dikembangkan oleh Thomas L. Saaty pada tahun 1970-an. Gagasan utamanya adalah 
bahwa masalah kompleks lebih mudah diselesaikan bila dipecah menjadi bagian-bagian

<!-- page 3 -->
8 
berjenjang (hierarki), kemudian setiap bagian dinilai melalui perbandingan sederhana dua 
elemen sekaligus. AHP bertumpu pada empat prinsip: 
1) Dekomposisi: memecah masalah menjadi hierarki tujuan, kriteria, sub-kriteria, 
dan alternatif. 
2) Penilaian komparatif: membandingkan elemen secara berpasangan pada satu level 
terhadap elemen induknya. 
3) Sintesis prioritas: menggabungkan bobot dari semua level menjadi bobot global 
alternatif. 
4) Konsistensi logis: mengukur apakah rangkaian penilaian tidak saling bertentangan. 
AHP disebut metode multikriteria karena keputusan tidak ditentukan oleh satu ukuran, 
melainkan oleh gabungan beberapa kriteria yang masing-masing diberi bobot. 
d. Struktur Hierarki 
Hierarki AHP paling sederhana terdiri atas tiga level: 
Level 1  : Tujuan (Goal) 
Level 2  : Kriteria (K1, K2, ..., Kn) 
Level 3  : Alternatif (A1, A2, ..., Am) 
Hierarki dapat diperdalam dengan sub-kriteria di antara level kriteria dan alternatif. Aturan 
penting: elemen pada satu level dibandingkan hanya terhadap elemen induknya di level 
atasnya. Alternatif dibandingkan satu kali untuk setiap kriteria, sehingga bila ada 3 kriteria 
maka ada 3 matriks perbandingan alternatif. 
e. Skala Penilaian Saaty 
Penilaian kepentingan relatif memakai skala 1 sampai 9: 
Nilai
Definisi
Keterangan
1
Sama penting
Kedua elemen memberi kontribusi sama
3 
Sedikit lebih penting 
Pengalaman dan penilaian sedikit memihak 
satu elemen
5 
Lebih penting 
Pengalaman dan penilaian kuat memihak satu 
elemen
7 
Sangat penting 
Satu elemen sangat kuat didukung dan dominan 
dalam praktik
9 
Mutlak lebih penting 
Bukti yang mendukung satu elemen berada 
pada tingkat tertinggi
2, 4, 6, 8 
Nilai antara 
Dipakai bila diperlukan kompromi di antara 
dua nilai di atas
Kebalikan
1/3, 1/5, dan seterusnya 
Dipakai bila elemen kedua lebih penting 
daripada elemen pertama

<!-- page 4 -->
9 
Cara membaca: bila baris Harga dibandingkan dengan kolom Rasa bernilai 3, artinya Harga 
sedikit lebih penting daripada Rasa. Bila bernilai 1/3, artinya Rasa sedikit lebih penting 
daripada Harga. 
f. Matriks Perbandingan Berpasangan 
Hasil penilaian dituangkan dalam matriks persegi A berukuran n x n dengan sifat: 
• Diagonal bernilai 1: setiap elemen sama penting dengan dirinya sendiri, a(i,i) = 1. 
• Resiprokal: bila a(i,j) = x maka a(j,i) = 1/x. 
• Jumlah penilaian yang harus diisi hanya n(n-1)/2, yaitu segitiga atas. Segitiga bawah 
dihitung dari kebalikannya. Untuk n = 3 ada 3 penilaian, untuk n = 4 ada 6 penilaian, 
untuk n = 5 ada 10 penilaian. 
Dalam keadaan ideal (konsisten sempurna), berlaku a(i,j) x a(j,k) = a(i,k). Contohnya, bila 
A tiga kali lebih penting dari B dan B dua kali lebih penting dari C, maka A seharusnya 
enam kali lebih penting dari C. 
g. Prosedur Perhitungan Vektor Prioritas 
Misalkan A adalah matriks perbandingan berukuran n x n. 
Langkah 1. Jumlahkan setiap kolom. 
T(j) = jumlah a(i,j) untuk i = 1 sampai n 
Langkah 2. Normalisasi: bagi setiap elemen dengan total kolomnya. 
r(i,j) = a(i,j) / T(j) 
Setelah normalisasi, jumlah setiap kolom adalah 1. Normalisasi menyamakan skala 
sehingga tiap kolom menunjukkan proporsi. 
Langkah 3. Vektor prioritas (bobot): rata-rata setiap baris matriks ternormalisasi. 
w(i) = (jumlah r(i,j) untuk j = 1 sampai n) / n 
Jumlah seluruh w(i) harus 1. Nilai w(i) adalah bobot prioritas elemen ke-i. Cara rata-rata 
baris ini merupakan pendekatan terhadap eigenvector utama matriks. Perangkat lunak 
seperti Expert Choice menghitung eigenvector sebenarnya sehingga dapat berselisih sangat 
kecil pada angka desimal ke-3 atau ke-4. 
Langkah 4. Hitung λ maks (eigenvalue maksimum). 
Kalikan matriks A asli dengan vektor w, lalu bagi setiap hasil dengan w yang bersesuaian, 
kemudian ambil rata-ratanya: 
(A x w)(i) = jumlah a(i,j) x w(j) 
λ maks     = rata-rata dari [(A x w)(i) / w(i)] 
Pada matriks konsisten sempurna, λ maks sama dengan n. Semakin besar λ maks 
dibanding n, semakin tidak konsisten penilaian. 
h. Uji Konsistensi: CI, RI, dan CR 
Manusia tidak selalu konsisten. Seseorang bisa menilai A lebih penting dari B, B lebih 
penting dari C, tetapi C lebih penting dari A. AHP memeriksa hal ini dengan: 
CI = (λ maks - n) / (n - 1) 
CR = CI / RI 
• CI (Consistency Index): ukuran penyimpangan dari konsistensi sempurna. 
• RI (Random Index): rata-rata CI dari matriks yang diisi acak. RI dipakai sebagai 
pembanding agar CI dinilai relatif terhadap ukuran matriks.

<!-- page 5 -->
10 
• CR (Consistency Ratio): rasio CI terhadap RI. Penilaian dianggap dapat diterima bila 
CR < 0,1 (10 persen). 
Nilai RI menurut Saaty: 
N
1
2
3
4
5
6
7
8
9
10
RI
0
0
0,58
0,90
1,12
1,24
1,32
1,41
1,45
1,49
 
Matriks 1 x 1 dan 2 x 2 selalu konsisten (RI = 0) karena hanya ada satu penilaian bebas. Bila 
CR sama dengan atau lebih dari 0,1, penilaian perlu ditinjau ulang. 
 
5. Praktik Tertuntun 
Dikerjakan di luar Lab. Hasil dicocokkan dengan output yang tercantum. 
Langkah 1 – Perbandingan Antar Kriteria 
C1
C2
C3
C4
C5
C1
1
2
3
1
4
C2
0.5
1
2
1
2
C3
0.333
0.5
1
1
2
C4
1
1
1
1
3
C5
0.25
0.5
0.5
0.333
1
 
Total Kolom: 
C1=3.083, C2=5, C3=7.5, C4=4.333, C5=12 
Langkah 2 – Normalisasi Matriks & Bobot Prioritas 
Setiap sel dibagi dengan total kolomnya. Lalu jumlah per baris dibagi 5. 
C1
C2
C3
C4
C5
Total
Bobot
C1 
0.324
0.4
0.4
0.231
0.333
1.688
0.338
C2 
0.162
0.2
0.267
0.231
0.167
1.027
0.205
C3 
0.108
0.1
0.133
0.231
0.167
0.739
0.148
C4 
0.324
0.2
0.133
0.231
0.25
1.138
0.228
C5 
0.081
0.1
0.067
0.077
0.083
0.408
0.082
 
Bobot Kriteria: 
C1 = 0.338, C2 = 0.205, C3 = 0.148, C4 = 0.228, C5 = 0.082

<!-- page 6 -->
11 
Langkah 3 – Konsistensi 
1. Hitung CM (Consistency Measure) tiap kriteria: 
Rumus CM diperoleh dengan mengalikan setiap nilai pada baris matriks perbandingan 
dengan bobot prioritas masing-masing kriteria, kemudian menjumlahkan hasil 
perkaliannya. 
C1: 
CM C1 = (1 × 0,338) + (2 × 0,205) + (3 × 0,148) + (1 × 0,228) + (4 × 0,082) 
= 0,338 + 0,410 + 0,444 + 0,228 + 0,328 
= 1,748 
C2: 
CM C2 = (0,5 × 0,338) + (1 × 0,205) + (2 × 0,148) + (1 × 0,228) + (2 × 0,082) 
= 0,169 + 0,205 + 0,296 + 0,228 + 0,164 
= 1,062 
C3: 
CM C3 = (0,333 × 0,338) + (0,5 × 0,205) + (1 × 0,148) + (1 × 0,228) + (2 × 0,082) 
= 0,112 + 0,103 + 0,148 + 0,228 + 0,164 
= 0,755 
C4: 
CM C4 = (1 × 0,338) + (1 × 0,205) + (1 × 0,148) + (1 × 0,228) + (3 × 0,082) 
= 0,338 + 0,205 + 0,148 + 0,228 + 0,246 
= 1,165 
C5: 
CM C5 = (0,25 × 0,338) + (0,5 × 0,205) + (0,5 × 0,148) + (0,333 × 0,228) + (1 × 0,082) 
= 0,085 + 0,103 + 0,074 + 0,076 + 0,082 
= 0,420 
Menghitung CM dibagi bobot prioritas 
C1 = 1,748 / 0,338 = 5,172 
C2 = 1,062 / 0,205 = 5,180 
C3 = 0,755 / 0,148 = 5,101 
C4 = 1,165 / 0,228 = 5,110 
C5 = 0,420 / 0,082 = 5,122

<!-- page 7 -->
12 
2. Hitung Lamda Max 
Lambda maksimum diperoleh dengan menjumlahkan hasil pembagian CM dengan 
bobot prioritas, kemudian membaginya dengan jumlah kriteria. 
𝜆୫ୟ୶= 5,172 + 5,180 + 5,101 + 5,110 + 5,122
5
 
𝜆୫ୟ୶= 25,685
5
 
𝜆୫ୟ୶= 5,137 
3. Tentukan Konsistensi Indeks 
𝐶𝐼= 𝜆୫ୟ୶−𝑛
𝑛−1 
Diketahui: 
 𝜆୫ୟ୶= 5,137, 𝑛= 5 
Perhitungan: 
𝐶𝐼= 5,137 −5
5 −1
 
𝐶𝐼= 0,137
4
= 0,03425 
4. Konsistensi Rasio (CR) 
RI (n=5) = 1.12  
Rumus: 
𝐶𝑅= 𝐶𝐼
𝑅𝐼 
Perhitungan: 
𝐶𝑅= 0,03425
1,12
= 0,0306 
 
Langkah 4 - Perbandingan Alternatif per Kriteria 
 
C1 (Performa) 
D1 
D2 
D3 
D1 
1
3
4
D2 
0.333
1
2
D3 
0.25
0.5
1

<!-- page 8 -->
13 
 
Bobot Alternatif: D1=0.623, D2=0.239, D3=0.137 
 
C2 (Harga) 
D1
D2
D3
D1 
1
0.5
0.333
D2 
2
1
0.5
D3 
3
2
1
 
Bobot: D1=0.164, D2=0.297, D3=0.539 (D3 paling murah) 
 
 
C3 (Baterai) 
D1
D2
D3
D1
1
2
2
D2
0.5
1
1
D3
0.5
1
1
 
Bobot: D1=0.50, D2=0.25, D3=0.25 
 
C4 (Service) 
D1
D2
D3
D1
1
2
3
D2
0.5
1
2
D3
0.333
0.5
1
 
Bobot: D1=0.539, D2=0.297, D3=0.164 
 
C5 (Desain) 
D1
D2
D3
D1
1
3
4
D2
0.333
1
2

<!-- page 9 -->
14 
D3
0.25
0.5
1
 
Bobot: D1=0.623, D2=0.239, D3=0.137 
 
Langkah 5 - Perengkingan Akhir 
Gunakan bobot kriteria × bobot alternatif: 
Alt
C1 0.338
C2 0.205
C3 0.148
C4 0.228
C5 0.082
Total
D1
0.623
0.164
0.50
0.539
0.623
0.49
D2
0.239
0.297
0.25
0.297
0.239
0.27
D3
0.137
0.539
0.25
0.164
0.137
0.24
 
Langkah 6 - Tentukan Perengkingan  
Hasil Akhir: 
 D1 (Laptop A) = 0.49 
D2 (Laptop B) = 0.27 
D3 (Laptop C) = 0.24 
 
6 Praktik Mandiri 
1. Deskripsi Kasus 
Seorang mahasiswa Sistem Informasi ingin membeli smartphone untuk mendukung 
aktivitas perkuliahan. Smartphone tersebut akan digunakan untuk mengikuti kelas daring, 
mengakses materi pembelajaran, menjalankan aplikasi produktivitas, mengambil foto 
dokumen, dan berkomunikasi. 
Mahasiswa memiliki tiga alternatif smartphone dengan karakteristik berbeda. Karena 
anggaran terbatas, mahasiswa harus menentukan pilihan berdasarkan beberapa kriteria 
secara bersamaan. 
2. Alternatif Smartphone 
Kode
Alternatif 
Karakteristik 
D1 
Smartphone A
Performa tinggi, tetapi harga relatif mahal 
D2 
Smartphone B
Performa dan harga seimbang 
D3 
Smartphone C
Harga lebih ekonomis dan baterai relatif tahan lama

<!-- page 10 -->
15 
Karakteristik di atas merupakan gambaran kasus untuk membantu praktikan menentukan 
penilaian, bukan bobot atau hasil perhitungan yang sudah ditetapkan. 
3. Kriteria Penilaian 
Kode
Kriteria 
Keterangan 
C1 
Performa 
Kemampuan menjalankan aplikasi dan multitasking 
C2 
Harga 
Keterjangkauan harga bagi mahasiswa 
C3 
Baterai 
Ketahanan baterai dalam penggunaan sehari-hari 
C4 
Kamera 
Kualitas kamera untuk memotret dokumen dan 
kebutuhan kuliah 
C5 
Penyimpanan
Kapasitas untuk aplikasi, dokumen, dan materi kuliah
4. Instruksi Pengerjaan 
Langkah 1 – Menyusun Hierarki Keputusan 
Buat hierarki AHP yang terdiri atas tujuan pemilihan smartphone terbaik, lima kriteria, 
dan tiga alternatif. 
Langkah 2 – Menentukan Perbandingan Antar Kriteria 
Buat matriks perbandingan berpasangan berukuran 5 × 5. Tentukan tingkat kepentingan 
setiap kriteria berdasarkan kebutuhan mahasiswa. 
Gunakan skala Saaty 1–9 beserta nilai kebalikannya. Berikan alasan singkat atas beberapa 
penilaian utama yang digunakan. 
Langkah 3 – Menghitung Bobot Prioritas Kriteria 
Hitung total setiap kolom, normalisasi matriks, jumlah setiap baris, dan bobot prioritas 
masing-masing kriteria. 
Langkah 4 – Menguji Konsistensi Matriks Kriteria 
Hitung CM, Lambda Max, CI, RI, dan CR. Gunakan nilai RI yang sesuai dengan jumlah 
kriteria. Jika CR ≥ 0,1, periksa kembali penilaian berpasangan dan lakukan revisi jika 
diperlukan. 
Langkah 5 – Menentukan Perbandingan Alternatif 
Buat lima matriks perbandingan alternatif berukuran 3 × 3, masing-masing untuk: 
1. Performa. 
2. Harga. 
3. Baterai. 
4. Kamera. 
5. Penyimpanan.

<!-- page 11 -->
16 
Tentukan nilai perbandingan D1, D2, dan D3 berdasarkan karakteristik alternatif. Untuk 
kriteria harga, alternatif yang lebih murah harus memperoleh prioritas lebih tinggi apabila 
keterjangkauan harga menjadi dasar penilaian. 
Langkah 6 – Menghitung Bobot Alternatif 
Hitung total kolom, lakukan normalisasi, dan tentukan bobot prioritas setiap alternatif 
untuk masing-masing kriteria. 
Langkah 7 – Menghitung Perangkingan Akhir 
Kalikan setiap bobot kriteria dengan bobot alternatif yang bersesuaian. Jumlahkan hasil 
perkalian untuk mendapatkan nilai akhir D1, D2, dan D3. 
Susun tabel perangkingan dengan format berikut: 
Alternatif 
Nilai Akhir
Peringkat
D1 – Smartphone A
 
 
D2 – Smartphone B
 
 
D3 – Smartphone C
 
 
Langkah 8 – Menyusun Kesimpulan 
Tentukan smartphone yang memperoleh nilai prioritas tertinggi. Jelaskan alasan 
pemilihannya berdasarkan hasil perhitungan dan kriteria yang paling berpengaruh 
terhadap keputusan. 
5. Ketentuan Pengumpulan 
Laporan praktik mandiri harus memuat: 
1. Identitas praktikan. 
2. Deskripsi masalah dan hierarki keputusan. 
3. Matriks perbandingan kriteria beserta alasan penilaiannya. 
4. Perhitungan normalisasi dan bobot prioritas kriteria. 
5. Pengujian konsistensi matriks kriteria. 
6. Lima matriks perbandingan alternatif beserta bobot prioritasnya. 
7. Perhitungan perangkingan akhir. 
8. Kesimpulan dan rekomendasi. 
Praktikan menentukan sendiri seluruh nilai perbandingan berdasarkan kasus. Tidak 
ada matriks numerik maupun bobot prioritas yang diberikan di awal. Seluruh 
proses perhitungan harus ditampilkan secara sistematis. 
 
7. Tugas Praktikum/Soal Modul 
Tugas praktikum akan diberikan di Lab pada saat praktikum dilaksanakan.
