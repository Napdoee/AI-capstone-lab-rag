---
source: moodle-prac.labsi.web.id/course-112/modul-2-file-Modul_20Praktikum_20II_20Praktikan_2.pdf
type: modul
course_id: 112
title: modul-2-file-Modul_20Praktikum_20II_20Praktikan_2
pages: 10
---

# modul-2-file-Modul_20Praktikum_20II_20Praktikan_2

<!-- page 1 -->
13 | H a l a m a n 
 
MODUL 2 
PREPROCESSING DATA : PEMBERSIHAN DATA 
 
 
2.1 Deskripsi Praktikum 
Praktikum ini membahas tahap preprocessing data, yaitu proses pembersihan (data cleaning). 
Mahasiswa akan berlatih menangani missing value, data duplikat, dan outlier, dan 
menyeragamkan format data kategorikal. Praktikum menggunakan dataset sintetis alumni 
Program Studi Sistem Informasi sebagai studi kasus. 
2.2 Syarat Kompetensi 
1. Pemahaman dasar pengolahan data menggunakan Python (pandas), termasuk 
membaca dataset, memilih kolom/baris, dan melakukan operasi sederhana pada 
DataFrame. 
2. Kemampuan membaca, memahami, dan menafsirkan dataset sederhana, termasuk 
membaca dataset, memilih kolom/baris, dan melakukan operasi sederhana pada 
DataFrame. 
3. Pemahaman dasar tipe data Python dan tipe data pada DataFrame, khususnya numerik 
(int, float) dan kategorikal (object/string). 
4. Kemampuan melakukan pemeriksaan dan manipulasi sederhana pada DataFrame, 
seperti head(), info(), describe(), filtering, serta membuat atau mengubah kolom. 
5. Pemahaman dasar konsep statistik deskriptif, khususnya mean, median, kuartil, 
minimum, maksimum, dan persentil. 
6. Kemampuan menggunakan kondisi logika dan operasi perbandingan dalam Python, 
seperti >, <, ==, >=, <=, serta penggunaan kondisi pada DataFrame. 
2.3 Tujuan Praktikum 
1. 
Mahasiswa mampu mengidentifikasi dan menangani missing value pada dataset 
menggunakan teknik imputasi yang sesuai. 
2. 
Mahasiswa mampu mengidentifikasi dan menangani data duplikat pada dataset. 
3. 
Mahasiswa mampu mendeteksi dan menangani outlier, baik menggunakan batas nilai 
logis maupun metode IQR (Interquartile Range). 
4. 
Mahasiswa mampu menangani inkonsistensi data kategorikal melalui proses normalisasi 
format data. 
2.4 Dasar Teori 
a. Preprocessing Data 
Preprocessing data adalah rangkaian proses untuk mengubah data mentah (raw data) hasil 
pengumpulan data menjadi data yang bersih, konsisten, dan siap digunakan pada tahap analisis 
maupun pemodelan. Data mentah sering kali memiliki berbagai masalah kualitas, seperti nilai 
yang hilang, data duplikat, nilai tidak wajar (outlier), maupun format yang tidak konsisten. Tanpa 
preprocessing yang baik, kualitas hasil analisis dan model data mining yang dibangun dapat 
menjadi tidak akurat atau bias, meskipun algoritma yang digunakan sudah tepat.

<!-- page 2 -->
14 | H a l a m a n 
 
b. Penanganan Missing Value 
Missing value adalah kondisi ketika suatu atribut pada baris data tidak memiliki nilai 
(kosong/NaN). Missing value dapat terjadi karena kesalahan input, data yang memang tidak 
tercatat, atau proses penggabungan data dari berbagai sumber. Beberapa pendekatan umum 
untuk menangani missing value adalah sebagai berikut. 
Teknik 
Penjelasan 
Penghapusan (deletion) 
Menghapus baris atau kolom yang mengandung missing value, 
umumnya dilakukan jika proporsi data yang hilang sangat kecil. 
Imputasi dengan 
mean/median 
Mengisi missing value pada atribut numerik dengan nilai rata-
rata (mean) atau nilai tengah (median), median lebih tahan 
terhadap outlier. 
Imputasi dengan modus 
Mengisi missing value pada atribut kategorikal dengan nilai 
yang paling sering muncul (modus). 
 
c. Penanganan Data Duplikat 
Data duplikat adalah baris data yang memiliki nilai identik (atau memiliki identifier yang sama) 
dengan baris data lain pada dataset. Data duplikat dapat muncul akibat kesalahan proses input 
atau penggabungan data dari beberapa sumber, dan perlu dihapus agar tidak menyebabkan bias 
pada hasil analisis, misalnya suatu objek data mendapat bobot pengaruh yang lebih besar hanya 
karena tercatat berulang kali. 
d. Penanganan Outlier 
Outlier adalah nilai data yang menyimpang secara signifikan dari pola umum data lainnya. Outlier 
dapat berupa nilai yang secara logis tidak valid (misalnya IPK bernilai negatif atau kehadiran lebih 
dari 100%), maupun nilai ekstrem yang valid namun jauh dari sebaran data pada umumnya. Salah 
satu metode statistik yang umum digunakan untuk mendeteksi outlier adalah metode IQR 
(Interquartile Range), dengan langkah sebagai berikut. 
1. Menghitung kuartil pertama (Q1) dan kuartil ketiga (Q3) dari data. 
2. Menghitung IQR = Q3 − Q1. 
3. Menentukan batas bawah = Q1 − 1,5×IQR dan batas atas = Q3 + 1,5×IQR. 
4. Data yang berada di luar batas bawah dan batas atas dianggap sebagai outlier. 
 
Visualisasi boxplot umum digunakan untuk membantu mengidentifikasi outlier secara visual, 
karena secara langsung menggambarkan Q1, Q3, median, serta titik-titik data yang berada di 
luar batas IQR. 
 
e. Normalisasi Format Data Kategorikal 
Selain masalah nilai, data kategorikal sering memiliki masalah format yang tidak seragam, 
misalnya perbedaan huruf kapital ("Ya" vs "ya"), spasi berlebih, atau penulisan kategori yang tidak

<!-- page 3 -->
15 | H a l a m a n 
 
konsisten. Normalisasi format string (seperti menghapus spasi berlebih dan menyeragamkan 
huruf menjadi huruf kecil) perlu dilakukan agar kategori yang sebenarnya sama tidak dianggap 
sebagai kategori yang berbeda oleh sistem. 
2.5 Tahapan Praktikum 
Praktikum ini menggunakan dataset dataset_raw_100_alumni.csv yang berisi data 100 alumni 
Program Studi Sistem Informasi. 
A. Persiapan dan Import Library 
Import seluruh library yang dibutuhkan pada praktikum ini. 
 
B. Memuat dan Memahami Dataset 
1. Baca dataset dan periksa ukurannya. 
 
2. Periksa tipe data dan ringkasan struktur dataset. 
 
3. Tampilkan lima baris pertama dataset. 
 
 
C. Slicing Data (Membuat Subset Atribut)

<!-- page 4 -->
16 | H a l a m a n 
 
Buat subset data yang akan digunakan untuk kasus prediksi kelulusan tepat waktu mahasiswa 
semester 4, terdiri atas atribut NIM, Tahun_Masuk, Jalur_Masuk, UKT, IPK_Lulus, IP_Sem1, 
IP_Sem2, IP_Sem3, Kehadiran, MK_Mengulang_Sem3, Cuti, dan Kelulusan. 
 
D. Pembersihan Data (Data Cleaning) 
1. Tampilkan statistik deskriptif atribut numerik sebagai langkah awal pemeriksaan kualitas data. 
 
2. Penanganan Missing Value 
a. Buat fungsi untuk memeriksa jumlah missing value, lalu jalankan pada subset data. 
 
b. Periksa proporsi (persentase) missing value pada setiap atribut. Hasil kode ini berupa 
persentase jumlah missing value dalam setiap atribut.

<!-- page 5 -->
17 | H a l a m a n 
 
 
c. Tampilkan baris data yang memiliki missing value pada atribut IP_Sem2, lalu lakukan imputasi 
menggunakan median. 
 
 
d. Tampilkan baris data yang memiliki missing value pada atribut Jalur_Masuk (kategorikal), lalu 
lakukan imputasi menggunakan modus.

<!-- page 6 -->
18 | H a l a m a n 
 
3. Penanganan Duplicate 
a. Periksa jumlah baris data yang identik (duplikat seluruh atributnya) pada dataset. 
 
b. Periksa duplikasi berdasarkan identifier NIM, karena data yang identik pada seluruh kolom 
belum tentu sama dengan data yang memiliki NIM sama namun sebagian nilai kolom lain berbeda. 
 
c. Hapus data duplikat dan atur ulang indeks DataFrame. Hasil kode menunjukkan jumlah baris 
data setelah penghapusan data duplikat. Bandingkan dengan ukuran data sebelum pembersihan.

<!-- page 7 -->
19 | H a l a m a n 
 
4 Penanganan Outlier – Nilai Tidak Valid 
a. Periksa nilai minimum dan maksimum setiap atribut numerik untuk menemukan nilai yang tidak 
valid secara logis. Atribut yang memiliki nilai minimum dan maksimum melewati batas, 
menandakan memiliki nilai yang tidak valid. 
 
b. Untuk atribut IP_Sem2 (rentang valid 0–4), ubah nilai yang tidak valid menjadi missing value, 
lalu lakukan imputasi dengan median.

<!-- page 8 -->
20 | H a l a m a n 
 
5 Deteksi Outlier dengan IQR dan Visualisasi Boxplot 
a. Buat fungsi untuk mendeteksi outlier menggunakan metode IQR. 
 
b. Terapkan fungsi tersebut pada atribut IP_Sem2, lalu visualisasikan sebarannya dengan 
boxplot. Jika terdapat data yang melewati batas bawah atau batas atas, maka objek data tampil 
dalam tabel atau terlihat dari boxplot.

<!-- page 9 -->
21 | H a l a m a n 
 
 
6 Normalisasi Format String 
a. Periksa nilai unik pada atribut Jalur_Masuk untuk melihat inkonsistensi format penulisan. 
 
b. Normalisasi format string dengan menghapus spasi berlebih dan menyeragamkan menjadi 
huruf kecil.

<!-- page 10 -->
22 | H a l a m a n 
 
2.6 Praktik Mandiri 
Kerjakan latihan berikut menggunakan dataset dataset_raw_100_alumni.csv (gunakan subset 
df_sem4_raw yang sama seperti pada Tahapan Praktikum). 
1. Lakukan imputasi missing value pada atribut IP_Sem1, Kehadiran, dan IPK_Lulus 
menggunakan median, serta atribut UKT dan Cuti menggunakan modus. Pastikan tidak ada 
lagi missing value tersisa pada dataset. 
2. Tangani nilai atribut Kehadiran yang tidak valid (di luar rentang 0–100): ubah menjadi missing 
value, tampilkan baris yang setelah perubahan ke missing value, lalu lakukan imputasi ulang 
dengan median, cek batas maksimum dan minimum setelah imputasi. 
3. Deteksi outlier menggunakan metode IQR dan buat visualisasi boxplot untuk atribut IP_Sem1 
dan Kehadiran. Jelaskan apakah ditemukan outlier pada masing-masing atribut tersebut. 
4. Normalisasi format string (strip dan huruf kecil) pada atribut Cuti dan Kelulusan, serta 
perbaiki nilai atribut UKT yang tidak konsisten. 
 
2.7 Tugas Praktikum 
Tugas akan diberikan saat pelaksanaan praktikum.
