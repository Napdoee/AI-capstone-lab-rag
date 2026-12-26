---
source: moodle-prac.labsi.web.id/course-107/modul-2-metode-ahp-lanjutan-file-Modul2.pdf
type: modul
course_id: 107
title: modul-2-metode-ahp-lanjutan-file-Modul2
pages: 12
---

# modul-2-metode-ahp-lanjutan-file-Modul2

<!-- page 1 -->
17 
 
Modul Praktikum 2: Metode AHP Lanjutan  
       1. Deskripsi 
Modul ini memperdalam AHP dengan tiga topik: (1) mendeteksi dan memperbaiki penilaian 
yang tidak konsisten, (2) menghitung bobot pada hierarki yang memiliki sub-kriteria, dan (3) 
analisis sensitivitas, yaitu mengamati bagaimana perubahan penilaian memengaruhi peringkat 
akhir. Praktikan juga belajar menginterpretasi hasil sebagai dasar rekomendasi. 
Tool yang diperlukan: 
• Microsoft Excel  
• Kalkulator ilmiah 
Aturan penggunaan AI: 
• Praktik Tertuntun: AI boleh dipakai untuk menjelaskan konsep resiprokal, inkonsistensi, 
dan sensitivitas. 
• Praktik Mandiri: AI boleh dipakai untuk memeriksa hasil setelah selesai. 
• Tugas Praktikum: AI tidak diperbolehkan. 
 
2. Syarat Kompetensi 
• Mampu menghitung normalisasi, vektor prioritas, λ maks, CI, dan CR (Modul 1). 
• Memahami skala Saaty dan sifat resiprokal. 
• Mampu membuat tabel hitung AHP di Excel. 
 
3. Standar Kompetensi 
Setelah menyelesaikan modul ini, praktikan mampu: 
• Menjelaskan sifat resiprokal dan konsep transitivitas penilaian. 
• Mendeteksi sumber inkonsistensi dan memperbaikinya dengan alasan yang dapat 
dipertanggungjawabkan. 
• Menghitung bobot global pada hierarki dengan sub-kriteria. 
• Melakukan analisis sensitivitas dengan mengubah satu atau beberapa nilai 
perbandingan dan mencatat dampaknya. 
• Menginterpretasi bobot prioritas, peringkat, dan kontribusi tiap kriteria terhadap hasil 
akhir.

<!-- page 2 -->
18 
 
 
4. Dasar Teori  
a. Dari Perhitungan Manual ke Excel 
Excel tidak mengubah metode AHP. Rumus yang dipakai tetap sama dengan Modul 1, 
hanya cara mengerjakannya diganti dari menulis angka menjadi menulis formula. 
Keuntungannya ada tiga: hasil tidak salah hitung, perubahan satu nilai langsung 
memperbarui seluruh hasil, dan template yang sama dapat dipakai untuk kasus lain. 
Konsekuensinya, kesalahan tidak lagi berupa salah hitung, tetapi salah rumus atau salah 
referensi sel. 
Pemetaan langkah AHP manual ke formula Excel (alamat sel mengikuti tata letak pada 
Praktik Tertuntun): 
Langkah 
AHP
Manual (Modul 1) 
Formula Excel 
Nilai 
kebalikan
menulis 1/x 
=1/C4 
Total kolom
menjumlah kolom
=SUM(B4:B8)
Normalisasi
elemen dibagi total kolom
=B4/B$9
Bobot (w)
rata-rata baris
=AVERAGE(B12:F12)
A x w
perkalian baris dengan w
=MMULT(B4:F4;$G$12:$G$16)
(A x w) / w
pembagian
=H12/G12
λ maks
rata-rata
=AVERAGE(I12:I16)
CI
(λ maks - n) / (n - 1)
=(B20-B19)/(B19-1)
RI
membaca tabel
=INDEX(RI!$B$2:$B$11;B19)
CR
CI / RI
=IF(B22=0;0;B21/B22)
Bobot global 
jumlah (bobot kriteria x bobot 
alternatif)
=SUMPRODUCT($B$4:$F$4;B5:F5)
Peringkat
mengurutkan
=RANK(G5;$G$5:$G$7;0)
Catatan penulisan: Excel dengan pengaturan regional Indonesia memakai titik koma (;) 
sebagai pemisah argumen dan koma sebagai tanda desimal. Bila Excel memakai 
pengaturan regional Inggris, ganti ; dengan , dan koma desimal dengan titik. Modul ini 
menuliskan formula dengan ;. 
b. Referensi Sel: Relatif, Absolut, dan Campuran 
Saat formula disalin ke sel lain, alamat di dalamnya ikut bergeser kecuali dikunci dengan 
tanda $. 
Bentuk
Nama
Perilaku saat disalin
B7
Relative
kolom dan baris ikut bergeser
$B$7
Absolut
kolom dan baris tetap
B$7
campuran (baris dikunci)
baris tetap, kolom bergeser

<!-- page 3 -->
19 
Bentuk
Nama
Perilaku saat disalin
$B7
campuran (kolom dikunci)
kolom tetap, baris bergeser
Penerapan pada AHP: 
• Normalisasi =B4/B$9 disalin ke seluruh matriks 5 x 5. Pembilang B4 harus bergeser 
mengikuti sel, sedangkan penyebut harus selalu mengambil total kolom yang 
bersangkutan pada baris 9. Karena itu baris 9 dikunci (B$9), kolom dibiarkan 
bergeser. 
• Pada =MMULT(B4:F4;$G$12:$G$16), baris matriks bergeser ketika disalin ke 
bawah (relatif), tetapi vektor bobot w selalu sama sehingga dikunci penuh. 
• Kesalahan paling sering: lupa mengunci. Gejalanya, baris pertama benar tetapi baris 
berikutnya salah karena penyebut ikut bergeser ke sel kosong. 
c. Fungsi Excel yang Dipakai 
 SUM(rentang) dan AVERAGE(rentang): menjumlah dan merata-rata. 
 MMULT(matriks1; matriks2): perkalian matriks. Pada modul ini dipakai untuk 
mengalikan satu baris (1 x 3) dengan vektor w (3 x 1) sehingga hasilnya satu angka. 
Pada Excel versi lama, fungsi ini bisa meminta penekanan Ctrl+Shift+Enter. Cara 
alternatif tanpa MMULT: =B4*$E$10+C4*$E$11+D4*$E$12. 
 ROWS(rentang): menghitung jumlah baris, dipakai untuk memperoleh ukuran 
matriks n secara otomatis. 
 INDEX(rentang; posisi): mengambil nilai pada posisi tertentu. Dipakai untuk 
membaca RI dari tabel menurut n. 
 IF(kondisi; jika benar; jika salah): dipakai untuk status konsistensi dan penanganan 
RI nol. 
 SUMPRODUCT(rentang1; rentang2): menjumlahkan hasil kali pasangan elemen, 
cocok untuk bobot global. 
 RANK(nilai; rentang; 0): peringkat, 0 berarti urut dari terbesar 
5. Praktik Tertuntun 
Kasus: Seorang mahasiswa Sistem Informasi memilih laptop untuk perkuliahan. Kriteria: C1 
Performa, C2 Harga, C3 Baterai, C4 Service, C5 Desain. Alternatif: D1 (Laptop A), D2 
(Laptop B), D3 (Laptop C). 
Tujuan: memindahkan seluruh langkah AHP (total kolom, normalisasi, bobot, uji konsistensi, 
bobot global) ke Excel dengan formula, lalu mencocokkan hasilnya dengan hitungan manual. 
Rumus yang dipakai (sama dengan Modul 1): 
Langkah
Rumus
Keterangan
Kebalikan
a(j,i) = 1 / a(i,j)
segitiga bawah dari segitiga atas
Total kolom
T(j) = jumlah a(i,j)
jumlah setiap kolom
Normalisasi
r(i,j) = a(i,j) / T(j)
setiap sel dibagi total kolomnya
Bobot 
prioritas
w(i) = jumlah r(i,j) / n 
rata-rata baris 
A x w (CM) 
CM(i) = jumlah a(i,j) x w(j) 
baris matriks asli dikali vektor 
bobot

<!-- page 4 -->
20 
Langkah
Rumus
Keterangan
Rasio
CM(i) / w(i)
dihitung untuk setiap baris
λ maks
rata-rata dari CM(i) / w(i)
CI
(λ maks - n) / (n - 1)
CR
CI / RI
konsisten bila CR < 0,1
Bobot global
jumlah (w kriteria(j) x w alternatif(i) 
pada kriteria(j))
nilai akhir 
 
Catatan penulisan: formula di bawah memakai pemisah ; dan koma desimal (pengaturan 
regional Indonesia). Bila Excel memakai pengaturan regional Inggris, ganti ; dengan , dan 
koma desimal dengan titik. Nilai pecahan diketik sebagai formula (=1/2), bukan 1/2, karena 
Excel dapat membacanya sebagai tanggal. 
Langkah 1 – Siapkan Workbook dan Sheet RI 
1. Buat workbook baru, simpan dengan nama AHP_Laptop.xlsx. 
3. Isi A1 n dan A2 RI. Isi B1 – K1  dengan angka 1 sampai 10 dan B2 – K2 dengan nilai 
berikut. 
n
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
 
Output: sel D2 bernilai 0,58 (n = 3) dan F2 bernilai 1,12 (n = 5). 
Langkah 2 – Buat Sheet Kriteria (Matriks Perbandingan 5 x 5) 
Tambahkan sheet baru bernama Kriteria. Isi sel berikut. 
Sel
Isi
B3:F3
C1, C2, C3, C4, C5
A4:A8
C1, C2, C3, C4, C5
B4, C5, D6, E7, F8
1 (diagonal)
 
Isi segitiga atas (input penilaian). Segitiga atas adalah sel di kanan diagonal. Hanya sel ini 
yang diketik, sedangkan segitiga bawah dibuat dengan formula. 
Sel
Pasangan
Isi
C4
C1 terhadap C2
2
D4
C1 terhadap C3
3
E4
C1 terhadap C4
2
F4
C1 terhadap C5
4
D5
C2 terhadap C3
3
E5
C2 terhadap C4
2

<!-- page 5 -->
21 
Sel
Pasangan
Isi
F5
C2 terhadap C5
2
E6
C3 terhadap C4
1
F6
C3 terhadap C5
2
F7
C4 terhadap C5
3
 
Isi segitiga bawah (kebalikan, rumus a(j,i) = 1 / a(i,j)). 
Sel
Formula
B5
=1/C4
B6
=1/D4
B7
=1/E4
B8
=1/F4
C6
=1/D5
C7
=1/E5
C8
=1/F5
D7
=1/E6
D8
=1/F6
E8
=1/F7
 
Output: matriks perbandingan harus tampak seperti berikut. 
C1
C2
C3
C4
C5
C1
1
2
3
2
4
C2
0,5
1
3
2
2
C3
0,333
0,333
1
1
2
C4
0,5
0,5
1
1
3
C5
0,25
0,5
0,5
0,333
1
 
Langkah 3 – Hitung Total Kolom 
Rumus: T(j) = jumlah semua nilai pada kolom j. 
1. Isi A9 dengan Total. 
2. Di B9 ketik =SUM(B4:B8). 
3. Salin B9 ke C9:F9 (tarik gagang isian ke kanan). 
Output: 
Sel
B9
C9
D9
E9
F9
Nilai
2,583
4,333
8,500
6,333
12,000

<!-- page 6 -->
22 
 
Langkah 4 – Normalisasi Matriks dan Bobot Prioritas 
Rumus: r(i,j) = a(i,j) / T(j), lalu w(i) = jumlah r(i,j) / n. 
1. Isi A11 Normalisasi, B11:F11 dengan C1 sampai C5, G11 Bobot (w), H11 A x w, I11 
(A x w) / w. Isi A12:A16 dengan C1 sampai C5. 
2. Di B12 ketik =B4/B$9. Salin B12 ke seluruh blok B12:F16 (tarik ke kanan, lalu ke 
bawah). 
3. Di G12 ketik =AVERAGE(B12:F12). Salin ke G13:G16. 
4. Di G17 ketik =SUM(G12:G16) untuk memeriksa total bobot. 
Penjelasan B$9: tanda $ mengunci baris 9 agar penyebut selalu mengambil total kolom yang 
bersangkutan. Kolomnya tidak dikunci sehingga bergeser mengikuti sel yang disalin. 
Output (matriks normalisasi dan bobot): 
C1
C2
C3
C4
C5
Bobot (w)
C1
0,387
0,462
0,353
0,316
0,333
0,370
C2
0,194
0,231
0,353
0,316
0,167
0,252
C3
0,129
0,077
0,118
0,158
0,167
0,130
C4
0,194
0,115
0,118
0,158
0,250
0,167
C5
0,097
0,115
0,059
0,053
0,083
0,081
 
G17 harus bernilai 1,000. Setiap kolom normalisasi juga harus berjumlah 1 (periksa dengan 
=SUM(B12:B16)). 
Langkah 5 – Uji Konsistensi Kriteria 
5a. Hitung CM (A x w) dan rasionya. 
Rumus: CM(i) = jumlah a(i,j) x w(j). Pada Excel, perkalian baris matriks dengan vektor bobot 
memakai MMULT. 
1. Di H12 ketik =MMULT(B4:F4;$G$12:$G$16). Salin ke H13:H16. 
2. Di I12 ketik =H12/G12. Salin ke I13:I16. 
Penjelasan $G$12:$G$16: vektor bobot selalu sama untuk setiap baris, sehingga dikunci 
penuh. Baris matriks B4:F4 dibiarkan bergeser ke bawah. 
Output: 
CM (H)
CM / w (I)
C1
1,922
5,193
C2
1,322
5,249
C3
0,667
5,143
C4
0,852
5,103
C5
0,420
5,165
 
5b. Hitung λ maks, CI, RI, dan CR.

<!-- page 7 -->
23 
Isi label A19 sampai A24: n, λ maks, CI, RI, CR, Status. Lalu isi: 
Sel 
Besara
n
Rumus matematika 
Formula Excel 
H4
n
banyak kriteria
=ROWS(B4:F8)
H5
λ maks
rata-rata dari CM / w
=AVERAGE(I12:I16)
H6
CI
(λ maks - n) / (n - 1)
=(B20-B19)/(B19-1)
H7
CR
CI / RI
= B21/F2
 
Output: 
Besaran
Nilai
n
5
λ maks
5,171
CI
0,043
CR
0,038
 
Langkah 6 – Matriks Perbandingan Alternatif untuk C1 Performa 
A. Judul dan label. Isi A18 C1. Isi B18:D18 dan A19:A21 dengan D1, D2, D3. Isi A22 Total. 
Isi B35:D35 dan buat tabel normalisasi, isi A25 dengan C1, isi A26:A28 dan B25:D25 dengan 
D1, D2, D3. Isi E25 Bobot (w). 
B. Ketik matriks perbandingan. Ketik isi tiap sel sesuai tabel berikut  
C1
D1
D2
D3
D1
1
3
4
D2
=1/C19
1
2
D3
=1/D19
=1/D20
1
 
Hasil yang tampil di Excel: 
D1
D2
D3
D1
1
3,000
4,000
D2
0,333
1
2,000
D3
0,250
0,500
1
 
B. Hitung total kolom. Di B22 ketik =SUM(B19:B21), lalu salin ke C22 dan D22. 
B7
C7
D7
Total
1,583
4,500
7,000

<!-- page 8 -->
24 
C. Normalisasi dan bobot. Di B26 ketik =B19/B$22 dan salin ke seluruh B26:D28 (setiap 
sel dibagi total kolomnya). Di E25 ketik =AVERAGE(B26:D26) dan salin ke E27:E28.  
D1
D2
D3
Bobot (E)
D1
0,632
0,667
0,571
0,623
D2
0,211
0,222
0,286
0,239
D3
0,158
0,111
0,143
0,137
 
Langkah 7 – Salin Blok ke Kanan untuk Empat Kriteria Lainnya 
1. Pilih area A18:E28 (blok C1 Performa). 
2. Tekan Ctrl + C. 
3. Klik sel G18, lalu tekan Ctrl + V. Blok kedua muncul di kolom I sampai O. 
4. Ulangi penempelan di M18 (blok ketiga), S18 (blok keempat), dan Y18 (blok kelima). 
Setelah ditempel, ubah dua hal saja pada setiap blok baru: (a) judul pada sel kiri atas 
blok (misalnya G18 menjadi C2 dan seterusnya). Lanjutkan untuk menghitung nilai 
kebalikan dan normalisasi tiap kriteria lainnya. Berikut untuk isi dari tabelnya : 
 
C2 Harga 
C2
D1
D2
D3
D1
1
=1/2
=1/3
D2
=1/I19
1
=1/2
D3
=1/J19
=1/J20
1
 
Hasil yang tampil di Excel: 
D1
D2
D3
D1
1
0,500
0,333
D2
2,000
1
0,500
D3
3,000
2,000
1
Total kolom 6,000; 3,500; 1,833. 
 
C. Normalisasi dan bobot 
D1
D2
D3
Bobot (E)
D1
0,167
0,143
0,182
0,164
D2
0,333
0,286
0,273
0,297
D3
0,500
0,571
0,545
0,539

<!-- page 9 -->
25 
C3 Baterai 
C3
D1
D2
D3
D1
1
2
2
D2
=1/019
1
1
D3
=1/P19
=1/P20
1
 
Hasil yang tampil di Excel: 
D1
D2
D3
D1
1
2,000
2,000
D2
0,500
1
1
D3
0,500
1
1
Total kolom 2,000; 4,000; 4,000. 
 
C. Normalisasi dan bobot 
D1
D2
D3
Bobot (E)
D1
0,500
0,500
0,500
0,500
D2
0,250
0,250
0,250
0,250
D3
0,250
0,250
0,250
0,250
 
C4 Service 
C4
D1
D2
D3
D1
1
2
3
D2
=1/U19
1
2
D3
=1/V19
=1/V20
1
Hasil yang tampil di Excel: 
D1
D2
D3
D1
1
2,000
3,000
D2
0,500
1
2,000
D3
0,333
0,500
1
Total kolom (Z33, AA33, AB33): 1,833; 3,500; 6,000. 
 
C. Normalisasi dan bobot 
D1
D2
D3
Bobot (E)
D1
0,545
0,571
0,500
0,539

<!-- page 10 -->
26 
D1
D2
D3
Bobot (E)
D2
0,273
0,286
0,333
0,297
D3
0,182
0,143
0,167
0,164
 
C5 Desain 
C5
D1
D2
D3
D1
1
3
4
D2
=1/AA19
1
2
D3
=1/AB19
=1/AB20
1
 
Hasil yang tampil di Excel: 
D1
D2
D3
D1
1
3,000
4,000
D2
0,333
1
2,000
D3
0,250
0,500
1
 
Total kolom 1,583; 4,500; 7,000. 
 
C. Normalisasi dan bobot.  
D1
D2
D3
Bobot (E)
D1
0,632
0,667
0,571
0,623
D2
0,211
0,222
0,286
0,239
D3
0,158
0,111
0,143
0,137
 
Langkah 8 – Sheet Sintesis (Perangkingan Akhir) 
Rumus: bobot global D(i) = jumlah [ w kriteria(j) x w alternatif(i) pada kriteria(j) ]. 
Perangkingan juga dikerjakan pada sheet Kriteria yang sama, tidak pada sheet baru. Letakkan 
di bawah blok alternatif, mulai baris 31 (blok alternatif berakhir di baris 28). Bobot kriteria 
diambil dari G12:G16, sedangkan bobot alternatif diambil dari kolom bobot setiap blok. 
Sel
Isi
A31
Perangkingan Akhir
A32
Alternatif
B32:F32
C1, C2, C3, C4, C5
G32
Nilai Akhir
H32
Peringkat

<!-- page 11 -->
27 
Sel
Isi
A33
Bobot kriteria
B33
=G12
C33
=G13
D33
=G14
E33
=G15
F33
=G16
A34:A36
D1, D2, D3
B34, B35, B36
=E36, =E37, =E38 (bobot blok C1 Performa)
C34, C35, C36
=M36, =M37, =M38 (bobot blok C2 Harga)
D34, D35, D36
=U36, =U37, =U38 (bobot blok C3 Baterai)
E34, E35, E36
=AC36, =AC37, =AC38 (bobot blok C4 Service)
F34, F35, F36
=AK36, =AK37, =AK38 (bobot blok C5 Desain)
G34
=SUMPRODUCT($B$33:$F$33;B34:F34) (salin ke G35 dan G36)
H34
=RANK(G34;$G$34:$G$36;0) (salin ke H35 dan H36)
G37
=SUM(G34:G36) (harus 1,000)
 
Tautan ke sel pada sheet yang sama ditulis tanpa nama sheet. Karena seluruh perhitungan 
berada pada satu sheet, perubahan satu nilai penilaian (misalnya C4) langsung memperbarui 
bobot, nilai akhir, dan peringkat tanpa berpindah sheet. 
Output: 
Alternatif 
C1 
(0,370)
C2 
(0,252)
C3 
(0,130)
C4 
(0,167)
C5 
(0,081)
Nilai 
Akhir
Peringkat
D1 – 
Laptop A
0,623 
0,164 
0,500 
0,539 
0,623 
0,477 
1 
D2 – 
Laptop B
0,239 
0,297 
0,250 
0,297 
0,239 
0,265 
2 
D3 – 
Laptop C
0,137 
0,539 
0,250 
0,164 
0,137 
0,258 
3 
 
Rekomendasi: D1 (Laptop A) dengan nilai akhir 0,477 menempati peringkat 1. Alasannya, 
D1 unggul pada C1 Performa (bobot kriteria 0,370, kriteria terpenting) dengan bobot alternatif 
0,623, serta pada C4 Service dan C5 Desain. D3 (Laptop C) hanya unggul pada Harga (0,539) 
tetapi Harga hanya berbobot 0,252, sehingga tidak cukup untuk mengejar D1.

<!-- page 12 -->
28 
6 Praktik Mandiri 
Kasus: Pemilihan penyedia internet (ISP) untuk laboratorium kampus. Kriteria: K1 
Kecepatan, K2 Harga, K3 Stabilitas, K4 Layanan Teknis. Alternatif: ISP A, ISP B, ISP C. Pada 
kriteria Harga, penyedia yang lebih murah dinilai lebih unggul. 
Data penilaian (segitiga atas): 
Matriks kriteria (4 x 4): 
Pasangan
K1-K2
K1-K3
K1-K4
K2-K3
K2-K4
K3-K4
Nilai
2
1/2
3
1/3
2
4
 
Matriks alternatif (3 x 3): 
Kriteria
A-B
A-C
B-C
K1 Kecepatan
3
5
2
K2 Harga
1/2
1/4
1/2
K3 Stabilitas
1/3
1/2
2
K4 Layanan Teknis
2
1/3
1/5
 
6.1 Buat workbook dengan sheet Kriteria 
6.2 Isi segitiga atas dengan data di atas (pecahan diketik sebagai formula, misalnya =1/2). 
Segitiga bawah wajib berisi formula kebalikan. 
6.3 Hitung total kolom, normalisasi, bobot, CM, λ maks, CI, RI, dan CR untuk matriks kriteria.  
6.4 Lakukan hal yang sama untuk keempat matriks alternatif 
6.5 Susun tabel perangkingan akhir pada sheet Kriteria (di bawah blok alternatif) yang 
menautkan bobot dari matriks kriteria dan keempat blok alternatif, kemudian hitung nilai akhir 
dengan SUMPRODUCT dan peringkat dengan RANK. 
6.6 Tuliskan rekomendasi akhir berdasarkan hasil perhitungan, lengkap dengan alasannya. 
Hasil yang dikumpulkan: berkas Excel dan paragraf rekomendasi. 
 
7. Tugas Praktikum/Soal Modul 
“Tugas praktikum akan diberikan di Lab pada saat praktikum dilaksanakan.”
