---
source: moodle-prac.labsi.web.id/course-112/modul-3-file-Modul_20Praktikum_20III_20Praktikan_cropped.pdf
type: modul
course_id: 112
title: modul-3-file-Modul_20Praktikum_20III_20Praktikan_cropped
pages: 11
---

# modul-3-file-Modul_20Praktikum_20III_20Praktikan_cropped

<!-- page 1 -->
23 | H a l a m a n 
 
MODUL 3 
PREPROCESSING DATA : TRANSFORMASI DATA 
 
 
3.1 Deskripsi Praktikum 
Praktikum ini membahas tahap preprocessing data, yaitu transformasi (data transformation) data 
mentah agar siap digunakan pada tahap eksplorasi dan pemodelan. Mahasiswa akan berlatih 
melakukan encoding dan diskritisasi, scaling pada atribut numerik, reduksi dimensi data, serta 
memahami risiko data leakage dan cara mencegahnya. Praktikum menggunakan dataset sintetis 
alumni Program Studi Sistem Informasi sebagai studi kasus. 
3.2 Syarat Kompetensi 
1. Pemahaman dasar pengolahan data menggunakan Python (pandas) dan library scikit-
learn. 
2. Pemahaman dasar tentang konsep data cleansing (missing values, outlier, duplikasi). 
3. Pemahasan dasar tentang fitur dan target/label. 
4. Pemahaman dasar tentang data latih dan data uji. 
3.3 Tujuan Praktikum 
1. 
Mahasiswa mampu melakukan encoding data kategorikal (nominal dan ordinal) 
menggunakan One-Hot Encoding, Label Encoding, dan mapping manual. 
2. 
Mahasiswa mampu melakukan diskritisasi (binning) dan scaling pada atribut numerik. 
3. 
Mahasiswa mampu melakukan pemilihan atribut yang paling relevan dengan target 
menggunakan SelectKBest. 
4. 
Mahasiswa mampu melakukan reduksi dimensi data menggunakan PCA. 
5. 
Mahasiswa memahami konsep data leakage dan mampu menerapkan scaling secara 
benar setelah pembagian data latih dan data uji. 
 
3.4 Dasar Teori 
a. Preprocessing Data 
Preprocessing data adalah rangkaian proses untuk mengubah data mentah (raw data) hasil 
pengumpulan data menjadi data yang bersih, konsisten, dan siap digunakan pada tahap analisis 
maupun pemodelan. Data mentah sering kali memiliki berbagai masalah kualitas, seperti nilai 
yang hilang, data duplikat, nilai tidak wajar (outlier), maupun format yang tidak konsisten. Tanpa 
preprocessing yang baik, kualitas hasil analisis dan model data mining yang dibangun dapat 
menjadi tidak akurat atau bias, meskipun algoritma yang digunakan sudah tepat. 
Selain membersihkan data, preprocessing juga mencakup transformasi data (data 
transformation), yaitu proses mengubah representasi, format, atau skala data agar sesuai dengan 
kebutuhan analisis dan algoritma yang digunakan. Transformasi data dapat meliputi encoding 
untuk mengubah atribut kategorikal menjadi bentuk numerik, scaling untuk menyamakan skala

<!-- page 2 -->
24 | H a l a m a n 
 
antaratribut numerik, serta discretization untuk mengubah nilai numerik menjadi kategori atau 
interval tertentu. Transformasi yang tepat dapat membantu algoritma mengolah data secara lebih 
sesuai dengan karakteristik dan kebutuhannya. 
Tahap lainnya adalah reduksi data (data reduction), yaitu proses mengurangi jumlah data, jumlah 
atribut, atau dimensi data dengan tetap mempertahankan informasi yang relevan untuk analisis. 
Reduksi data dapat dilakukan melalui pemilihan atribut (feature selection) dan ekstraksi fitur 
(feature extraction. Sebagai contoh, feature selection menggunakan SelectKBest dapat 
membantu memilih atribut yang relevan terhadap target, sedangkan PCA dapat membentuk data 
dengan dimensi yang lebih sedikit namun tetap merepresentasikan variasi data. 
b. Encoding Data Kategorikal 
Sebagian besar algoritma data mining hanya dapat memproses data numerik, sehingga atribut 
kategorikal perlu diubah (encoding) menjadi bentuk numerik sebelum digunakan pada tahap 
pemodelan. 
Teknik Encoding 
Penjelasan 
Cocok untuk 
One-Hot Encoding 
Mengubah setiap kategori menjadi kolom 
biner (0/1) baru tanpa memberikan urutan 
antar kategori. 
Data 
nominal 
(tidak 
berurutan) 
Label Encoding 
Mengubah setiap kategori menjadi angka 
berdasarkan 
urutan 
tertentu 
(misalnya 
alfabetik). 
Data ordinal (dengan 
pengecekan urutan) 
Mapping manual 
Memetakan setiap kategori ke suatu angka 
secara eksplisit sesuai urutan/tingkatan yang 
ditentukan sendiri. 
Data 
ordinal 
dengan 
urutan yang jelas 
 
c. Diskritisasi (Binning) 
Diskritisasi adalah proses mengubah data numerik menjadi data kategorikal dengan 
mengelompokkannya ke dalam beberapa interval/kelas (bin). Teknik ini berguna misalnya untuk 
mengubah nilai IPK yang bersifat kontinu menjadi predikat kelulusan yang lebih mudah 
diinterpretasikan, seperti pada tabel berikut. 
Rentang IPK 
Predikat 
0 – 2,25 
Kurang 
2,26 – 2,75 
Cukup 
2,76 – 3,00 
Memuaskan 
3,01 – 3,50 
Sangat Memuaskan 
3,51 – 4,00 
Pujian

<!-- page 3 -->
25 | H a l a m a n 
 
 
d. Scaling 
Scaling adalah proses menyamakan rentang/skala nilai antar atribut numerik agar atribut dengan 
rentang nilai besar tidak mendominasi atribut dengan rentang nilai kecil pada saat pemodelan. 
Dua teknik scaling yang umum digunakan adalah sebagai berikut. 
Teknik 
Penjelasan 
StandardScaler 
Mentransformasi data sehingga memiliki rata-rata (mean) = 0 dan 
standar deviasi = 1 (menghasilkan skor-z). 
MinMaxScaler 
Mentransformasi data sehingga nilainya berada pada rentang 
tertentu, umumnya 0 sampai 1. 
 
e. Seleksi Fitur 
Seleksi fitur (feature selection) adalah proses memilih atribut yang paling relevan untuk analisis 
atau pemodelan berdasarkan kriteria tertentu, tanpa mengubah atribut terpilih menjadi fitur baru. 
Seleksi fitur bertujuan mengurangi jumlah atribut, menyederhanakan model, dan membantu 
mengurangi penggunaan fitur yang kurang relevan. Salah satu teknik yang digunakan adalah 
SelectKBest, yang memilih sejumlah fitur dengan skor tertinggi berdasarkan metode penilaian 
yang ditentukan. 
Teknik 
Penjelasan 
SelectKBest dengan f_classif 
Memilih sejumlah fitur dengan skor statistik F tertinggi 
berdasarkan uji ANOVA untuk melihat perbedaan rata-rata fitur 
numerik antar kelompok kelas target. Parameter k menentukan 
jumlah fitur yang dipilih. 
 
f. Ekstraksi Fitur 
Ekstraksi fitur (feature extraction) adalah proses membentuk fitur baru dari fitur-fitur yang sudah 
ada untuk merepresentasikan informasi dalam data dengan jumlah fitur yang lebih sedikit. Salah 
satu teknik yang digunakan adalah Principal Component Analysis (PCA), yaitu metode yang 
membentuk komponen utama berupa kombinasi linear dari fitur numerik. PCA bertujuan 
mengurangi dimensi data dengan mempertahankan sebanyak mungkin variasi informasi yang 
terdapat dalam data. Teknik ini dapat membantu menyederhanakan data, terutama ketika 
terdapat banyak fitur numerik yang saling berkorelasi. 
Teknik 
Penjelasan 
PCA 
Membentuk sejumlah komponen utama baru dari kombinasi fitur numerik. 
Parameter n_components menentukan jumlah komponen yang dihasilkan 
atau menetukan jumlah proporsi variasi data yang ingin dipertahankan. 
Setiap komponen menjelaskan sebagian variasi data, yang dapat dilihat 
melalui atribut Explained Variance Ratio.

<!-- page 4 -->
26 | H a l a m a n 
 
 
i. Data Leakage 
Data leakage adalah kondisi ketika informasi dari data uji (test set) secara tidak sengaja "bocor" 
dan memengaruhi proses pelatihan model, sehingga performa model tampak lebih baik dari 
kondisi sebenarnya saat diterapkan pada data baru. Salah satu penyebab data leakage yang 
umum 
terjadi 
adalah 
melakukan 
scaling 
(misalnya 
fit_transform() 
dengan 
StandardScaler/MinMaxScaler) pada seluruh dataset sebelum data dibagi menjadi data latih dan 
data uji. Praktik yang benar adalah membagi data terlebih dahulu (train_test_split), kemudian 
scaler di-fit hanya pada data latih (fit_transform pada X_train), dan selanjutnya digunakan untuk 
mentransformasi data uji (transform saja pada X_test) tanpa di-fit ulang. 
3.5 Tahapan Praktikum 
Praktikum ini menggunakan dataset dataset_cleaned_100_alumni.csv yang berisi data 100 
alumni Program Studi Sistem Informasi yang telah melewati proses pembersihan data pada 
praktikum II. 
A. Persiapan dan Import Library 
Import seluruh library yang dibutuhkan untuk transformasi data. 
 
B. Memuat dan Memahami Dataset 
1. Baca dataset dan periksa ukurannya. Sesuaikan path file dataset dengan lokasi penyimpanan 
dataset anda.

<!-- page 5 -->
27 | H a l a m a n 
 
2. Periksa statistik deskriptif atribut numerik. Hasil yang ditampilkan menunjukkan bahwa tidak 
ada missing value, data duplikat, maupun nilai tidak valid dalam data.  
 
3. Tampilkan sepuluh baris pertama dataset. 
 
C. Transformasi Data 
1. Encoding 
a. Terapkan One-Hot Encoding pada atribut nominal Jalur_Masuk.  
 
Hasil encoding berupa pembuatan atribut baru sesuai dengan jumlah nilai dalam atribut 
Jalur_Masuk. Nilai kolom hasil encoding Adalah biner, dimana nilai 1 menunjukkan jalur masuk 
mahasiswa tersebut.

<!-- page 6 -->
28 | H a l a m a n 
 
b. Terapkan Label Encoding pada atribut ordinal UKT. Label encoding digunakan untuk atribut 
berjenis ordinal. 
 
Hasil encoding berupa penggantian nilai kategori UKT menjadi angka terurut dimulai dari 0 yang 
disesuaikan dengan urutan alfabetik level UKT. 
c. Sebagai alternatif, terapkan encoding manual pada atribut UKT menggunakan mapping 
eksplisit agar urutan kategori terjamin sesuai tingkatannya. 
 
Hasil encoding atribut UKT dapat didefinisikan sendiri pemetaan angkanya, berbeda dengan 
LabelEncoder yang dimulai dari 0. 
 
d. Menghapus kolom UKT dan ukt_encoded, sehingga atribut yang digunakan untuk 
menunjukkan level UKT mahasiswa cukup kolom ukt_map_encoded.

<!-- page 7 -->
29 | H a l a m a n 
 
 
2. Diskritisasi 
Ubah atribut IPK_Lulus (numerik) menjadi atribut kategorikal predikat kelulusan menggunakan 
tabel rentang pada bagian Dasar Teori. 
 
3. Scaling 
a. Bandingkan rentang nilai (min, max, mean, std) atribut numerik yang akan di-scaling. 
 
Hasil menunjukkan beragamnya skala nilai dari atribut, sehingga perlu scaling untuk 
menyeragamkan skala nilai atribut numerik.

<!-- page 8 -->
30 | H a l a m a n 
 
 
b. Terapkan StandardScaler agar mean data menjadi 0 dan standar deviasi menjadi 1. 
 
c. Sebagai perbandingan, terapkan pula MinMaxScaler agar nilai data berada pada rentang 0–1. 
 
Pada implementasinya, kedua metode scaling ini cukup dilakukan salah satunya saja.

<!-- page 9 -->
31 | H a l a m a n 
 
D. Reduksi Data  
1. Seleksi Fitur 
Memilih fitur paling relevan untuk meningkatkan performa model. Nilai f_classif sesuai digunakan 
ketika atribut target berupa data kategorikal, serta fitur masukan berupa data numerik. k=5 berarti 
lima fitur dengan skor F tertinggi dipilih sebagai fitur yang paling relevan dengan target. 
 
2. Ekstraksi Fitur 
a. Mengurangi dimensi data dengan PCA. Fungsi PCA(n_components=2) digunakan untuk 
mengekstraksi fitur menjadi dua komponen utama (PC1 dan PC2) melalui fit_transform(), 
sehingga jumlah fitur menjadi lebih sedikit. Nilai parameter n_components juga dapat diganti 
dengan nilai desimal (mis : 0.9), yang membuat proses PCA melakukan reduksi data dengan 
tetap mempretahankan 90% variasi data.

<!-- page 10 -->
32 | H a l a m a n 
 
Nilai Explained Variance Ratio menunjukkan persentase variasi data awal yang dapat 
dipertahankan oleh kedua komponen tersebut. Semakin besar persentase Explained Variance 
Ratio, semakin banyak variasi data awal yang dapat direpresentasikan oleh dua komponen 
utama. Namun, persentase tersebut tidak secara langsung menunjukkan tingkat akurasi model.  
Hasil Explained Variance Ratio  sekitar 47.55%, berarti dua komponen utama mempertahankan 
47.55% variasi data awal, sedangkan 52,45% variasi lainnya tidak direpresentasikan oleh kedua 
komponen tersebut. 
 
F. Data Leakage: Scaling Setelah Pembagian Data 
Bagi dataset menjadi data latih dan data uji terlebih dahulu menggunakan train_test_split, 
kemudian lakukan scaling secara terpisah: scaler di-fit hanya pada data latih, lalu digunakan 
untuk mentransformasi data uji. Langkah ini penting untuk mencegah terjadinya data leakage.

<!-- page 11 -->
Perhatikan bahwa pada kode di atas, scaler.fit_transform() hanya dipanggil pada X_train, 
sedangkan pada X_test digunakan scaler.transform() saja (tanpa fit ulang). Jika fit_transform() 
diterapkan pada seluruh data (X) sebelum pembagian data latih dan uji, maka statistik (mean, 
std, atau min-max) dari data uji akan ikut mempengaruhi hasil scaling pada data latih — inilah 
salah satu bentuk data leakage yang harus dihindari.
