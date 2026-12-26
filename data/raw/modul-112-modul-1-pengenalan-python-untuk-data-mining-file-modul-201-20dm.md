---
source: moodle-prac.labsi.web.id/course-112/modul-1-pengenalan-python-untuk-data-mining-file-Modul_201_20DM.pdf
type: modul
course_id: 112
title: modul-1-pengenalan-python-untuk-data-mining-file-Modul_201_20DM
pages: 7
---

# modul-1-pengenalan-python-untuk-data-mining-file-Modul_201_20DM

<!-- page 1 -->
5 | H a l a m a n 
 
MODUL 1 
PENGENALAN PYTHON UNTUK DATA MINING 
 
1.1 Deskripsi Praktikum 
Praktikum ini mengenalkan mahasiswa pada lingkungan kerja Python untuk keperluan data 
mining, meliputi penggunaan Jupyter Notebook/Google Colab/IDE berbasis notebook lainnya, 
serta operasi dasar pustaka NumPy dan Pandas untuk memuat dan mengeksplorasi data. Selain 
aspek teknis, praktikum ini juga melatih mahasiswa untuk berpikir secara analitis dalam 
menerjemahkan permasalahan bisnis (business problem) menjadi permasalahan data (data 
problem). 
1.2. Syarat Kompetensi 
1. Mampu menginstal dan mengkonfigurasi lingkungan pemrograman Python di komputer. 
2. Mampu menjalankan kode Python pada Jupyter Notebook, Google Colab atau IDE 
berbasis notebook lainnya serta memahami konsep cell dan output. 
3. Mampu menulis program sederhana yang mencetak output ke layar. 
4. Memahami konsep dasar Python seperti variabel, tipe data, operator, ekspresi, dan 
pemanggilan fungsi sederhana 
5. Memahami penggunaan dasar list, tuple, dan dictionary serta akses elemen berdasarkan 
indeks atau key. 
6. Memahami bahwa dataset terdiri atas baris/objek data dan kolom/atribut, serta mengenali 
perbedaan tipe data numerik dan kategorikal. 
7. Mampu membaca dan memahami informasi yang disajikan dalam bentuk tabel, termasuk 
baris, kolom, dan nilai pada suatu atribut. 
8. Mampu memahami kode Python sederhana dan mengidentifikasi fungsi atau operasi yang 
dilakukan oleh suatu potongan kode. 
 
1.3. Standar Kompetensi 
1. Mahasiswa mampu menyiapkan dan menggunakan environment Python (Jupyter 
Notebook/Google Colab) untuk data mining. 
2. Mahasiswa mampu menggunakan operasi dasar NumPy untuk manipulasi data numerik 
dalam bentuk array. 
3. Mahasiswa mampu menggunakan Pandas untuk memuat, menampilkan, dan 
mengeksplorasi dataset dalam bentuk DataFrame. 
4. Mahasiswa mampu menerjemahkan sebuah business problem menjadi data problem serta 
mengidentifikasi fitur dan label dalam dataset.

<!-- page 2 -->
6 | H a l a m a n 
 
1.4. Dasar Teori 
a. Python untuk Data Mining 
Python merupakan bahasa pemrograman yang paling banyak digunakan dalam bidang data 
mining karena sintaksnya yang sederhana serta didukung oleh library yang lengkap, seperti 
NumPy, Pandas, Matplotlib, Scikit-learn, dan lainnya. Dalam data mining, Python digunakan pada 
hampir seluruh tahapan, mulai dari pengumpulan data, pembersihan data, eksplorasi data, 
pemodelan, hingga evaluasi model. 
b. Environment: Jupyter Notebook & Google Colab 
Jupyter Notebook adalah aplikasi berbasis web yang memungkinkan penggabungan kode, teks 
(markdown), dan visualisasi dalam satu dokumen interaktif yang disebut notebook (berekstensi 
.ipynb). Google Colab merupakan layanan Notebook berbasis cloud dari Google yang dapat 
diakses tanpa instalasi lokal dan menyediakan sumber daya komputasi gratis, termasuk akses 
GPU. Kedua environment ini umum digunakan dalam praktik data mining karena mendukung 
eksplorasi data secara bertahap dan interaktif. 
c. NumPy Dasar 
NumPy (Numerical Python) adalah pustaka fundamental untuk komputasi numerik di Python. 
NumPy menyediakan struktur data array multidimensi (ndarray) beserta berbagai fungsi operasi 
matematis yang efisien, yang menjadi dasar bagi banyak pustaka data science lainnya, termasuk 
Pandas. 
Fungsi/Objek 
Deskripsi 
np.array() 
Membuat objek array NumPy dari list atau data sejenis. 
np.arange() 
Membuat array berisi deret angka dengan interval tertentu. 
array.shape 
Menampilkan dimensi (baris, kolom) dari sebuah array. 
array.mean() / .sum() 
Menghitung rata-rata atau jumlah seluruh elemen array. 
array[i:j] 
Mengakses sebagian elemen array melalui indexing/slicing. 
 
d. Pandas Dasar 
Pandas adalah pustaka Python yang dibangun di atas NumPy dan dirancang khusus untuk 
manipulasi dan analisis data tabular. Dua struktur data utama dalam Pandas adalah Series (data 
satu dimensi) dan DataFrame (data dua dimensi berbentuk tabel dengan baris dan kolom), yang 
menjadi struktur paling umum digunakan untuk menyimpan dataset dalam data mining. 
Fungsi 
Deskripsi 
pd.read_csv() 
Membaca berkas CSV dan memuatnya ke dalam DataFrame. 
df.head() / df.tail() 
Menampilkan beberapa baris pertama/terakhir dari DataFrame. 
df.info() 
Menampilkan ringkasan struktur data: tipe data dan jumlah nilai 
non-null tiap kolom. 
df.describe() 
Menampilkan ringkasan statistik deskriptif (mean, std, min, max, 
dsb) untuk kolom numerik. 
df.shape 
Menampilkan jumlah baris dan kolom dari DataFrame.

<!-- page 3 -->
7 | H a l a m a n 
 
df.isnull().sum() 
Menghitung jumlah data kosong (missing value) pada setiap 
kolom. 
df['kolom'] 
Mengakses satu kolom tertentu dari DataFrame sebagai Series. 
df.loc[‘baris’,’kolom’] 
Memilih atau mengakses data pada DataFrame berdasarkan 
label indeks dan nama kolom 
df.iloc[‘baris’,’kolom’] 
Memilih atau mengakses data pada DataFrame berdasarkan 
posisi atau nomor indeks baris dan kolom 
 
e. Business Problem vs Data Problem 
Business problem adalah permasalahan yang dirumuskan dari sudut pandang bisnis atau 
organisasi, misalnya "perusahaan ingin mengurangi jumlah pelanggan yang berhenti 
berlangganan (churn)". Data problem adalah terjemahan teknis dari business problem tersebut 
ke dalam bentuk yang dapat diselesaikan menggunakan data dan algoritma, misalnya 
"memprediksi apakah seorang pelanggan akan churn atau tidak berdasarkan riwayat transaksi 
dan interaksinya". Kemampuan menerjemahkan business problem menjadi data problem 
merupakan langkah awal yang krusial sebelum masuk ke tahap pemodelan data mining. 
f. Label dan Fitur 
Dalam data problem, label (atau target) adalah variabel yang ingin diprediksi atau dijelaskan, 
sedangkan fitur (atau atribut/variabel prediktor) adalah variabel-variabel yang digunakan untuk 
memprediksi atau menjelaskan label tersebut. Sebagai contoh, pada kasus prediksi churn 
pelanggan, target-nya adalah status churn (ya/tidak), sedangkan fiturnya dapat berupa lama 
berlangganan, frekuensi transaksi, jumlah aduan, dan sebagainya. 
g. CRISP-DM (Cross-Industry Standard Process for Data Mining) 
CRISP-DM adalah kerangka kerja standar yang paling banyak digunakan dalam menjalankan 
proyek data mining, terdiri atas enam tahapan yang bersifat iteratif sebagai berikut. 
Tahap 
Deskripsi 
1. Business Understanding 
Memahami tujuan dan kebutuhan proyek dari sudut pandang 
bisnis, lalu merumuskannya menjadi definisi masalah data 
mining. 
2. Data Understanding 
Mengumpulkan data awal dan melakukan eksplorasi untuk 
mengenali karakteristik, kualitas, dan struktur data. 
3. Data Preparation 
Membersihkan dan mengolah data mentah menjadi dataset 
akhir yang siap digunakan untuk pemodelan. 
4. Modeling 
Memilih dan menerapkan teknik/algoritma data mining yang 
sesuai pada data yang telah disiapkan. 
5. Evaluation 
Mengevaluasi kualitas model terhadap tujuan bisnis sebelum 
digunakan lebih lanjut. 
6. Deployment 
Menerapkan hasil/model ke dalam proses bisnis nyata agar 
dapat dimanfaatkan pengguna.

<!-- page 4 -->
8 | H a l a m a n 
 
h. Dataset Mahasiswa 
Pada praktikum ini, anda akan menggunakan dataset sintetis yang dirancang untuk memberikan 
gambaran mengenai karakteristik akademik dan proses studi mahasiswa dalam konteks Early 
Warning System. 
Early Warning System dalam konteks akademik merupakan pendekatan yang dapat digunakan 
untuk membantu program studi mengidentifikasi mahasiswa yang memiliki karakteristik tertentu 
yang perlu mendapatkan perhatian akademik lebih lanjut. Untuk melakukan analisis tersebut, 
diperlukan data yang menggambarkan kondisi mahasiswa, baik dari sisi karakteristik individu, 
proses akademik, maupun hasil studinya. 
Dataset yang digunakan dalam praktikum ini terdiri dari 500 data mahasiswa dengan 16 atribut. 
Struktur dataset sebagai berikut : 
Atribut 
Deskripsi 
nim 
Nomor identitas mahasiswa 
tahun_masuk 
Tahun mahasiswa mulai masuk perguruan tinggi 
jenis_kelamin 
Jenis kelamin mahasiswa 
usia_masuk 
Usia mahasiswa ketika mulai masuk 
jalur_masuk 
Jalur masuk mahasiswa 
ipk_semester_1 
IPK mahasiswa pada semester 1 
ipk_semester_2 
IPK mahasiswa pada semester 2 
ipk_semester_3 
IPK mahasiswa pada semester 3 
ipk_semester_4 
IPK mahasiswa pada semester 4 
kehadiran_persen 
Persentase kehadiran mahasiswa 
aktivitas_lms_jam_minggu Rata-rata aktivitas mahasiswa pada LMS dalam jam per minggu 
mk_mengulang 
Jumlah mata kuliah yang diulang oleh mahasiswa 
sks_tahun_pertama 
Jumlah SKS yang ditempuh pada tahun pertama 
lama_studi_semester 
Lama studi mahasiswa dalam satuan semester 
tahun_lulus 
Tahun mahasiswa menyelesaikan studi 
terlambat_lulus 
Status apakah mahasiswa terlambat lulus atau tidak

<!-- page 5 -->
9 | H a l a m a n 
 
1.5 Praktik Tertuntun 
1. Menyiapkan Environment 
Buka Google Colab melalui https://colab.research.google.com, lalu buat notebook baru, atau 
buka Jupyter Notebook/IDE berbasis Notebook lainnya yang anda biasa gunakan. Beri nama 
notebook, misalnya Modul1_PengenalanDataMining.ipynb. 
2. Pada sel pertama notebook, tuliskan kode berikut untuk mengimpor library yang dibutuhkan. 
 
3. Buat array NumPy sederhana dan lakukan beberapa operasi dasar berikut. 
 
4. Unggah file dataset_early_warning_student.csv yang telah disiapkan ke Google Colab. 
apabila menggunakan Jupyter Notebook masukkan file dataset di folder yang sama dengan 
file notebook.  
Bagi penggunaan Google Colab, dapat menjalankan kode berikut untuk unggah file. Kemudian 
klik “Choose Files” yang tampil di bawah sel, dan pilih file dataset.

<!-- page 6 -->
10 | H a l a m a n 
 
Selanjutnya, muat dataset tersebut ke dalam sebuah DataFrame 
 
5. Lakukan eksplorasi awal terhadap dataset menggunakan fungsi-fungsi berikut, lalu amati 
hasilnya pada masing-masing sel. 
 
 
 
 
6. Berdasarkan hasil eksplorasi awal terhadap dataset, tuliskan hasil rumusan masalah data ke 
dalam sel Markdown (Text Cell) pada notebook menggunakan format berikut. 
### Rumusan Masalah Data 
**Business Problem:** ... 
**Data Problem:** ... 
**Label:** ... 
**Fitur:** ... 
**Tahap CRISP-DM saat ini:** Business Understanding & Data Understanding 
Membuat subset data dan pengolahan data sederhana 
7. Menampilkan tahun masuk seluruh mahasiswa di dataset.

<!-- page 7 -->
8. Membuat subset dataset yang berisi mahasiswa Perempuan yang masuk sebelum tahun 
2020 dan menampilkan subset dataset. 
 
9. Menampilkan rata-rata IPK mahasiswa yang lulus terlambat 
 
10. Menampilkan rata-rata IPK semester 1 mahasiswa Angkatan 2020 
 
11. Membuat subset data berdasarkan indeks kolom yaitu kolom 1-3 dan 6-16, menampilkan 
subset data dan menyimpannya ke file subset_data_mhs.csv
