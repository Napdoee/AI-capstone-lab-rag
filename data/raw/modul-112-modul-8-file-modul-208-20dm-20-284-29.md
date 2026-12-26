---
source: moodle-prac.labsi.web.id/course-112/modul-8-file-Modul_208_20DM_20_284_29.pdf
type: modul
course_id: 112
title: modul-8-file-Modul_208_20DM_20_284_29
pages: 8
---

# modul-8-file-Modul_208_20DM_20_284_29

<!-- page 1 -->
MODUL 8: CLUSTERING DAN EVALUASI CLUSTER 
Implementasi K-Means, Hierarchical Clustering, dan DBSCAN Menggunakan Alur Kerja Visual Orange 
8.1 Deskripsi Praktikum 
Praktikum ini membahas clustering, yaitu teknik unsupervised learning untuk mengelompokkan data 
berdasarkan kemiripan karakteristiknya tanpa menggunakan label target. Pada versi praktikum ini, 
mahasiswa akan membangun alur kerja visual (workflow) menggunakan Orange Data Mining untuk 
melakukan clustering dengan algoritma K-Means, Hierarchical (Agglomerative) Clustering, dan DBSCAN 
pada data akademik mahasiswa. 
Tahapan mencakup pemilihan fitur dan normalisasi/standardisasi data, penentuan jumlah cluster 
menggunakan Silhouette Score dan dendrogram, visualisasi sebaran cluster, penyusunan profil cluster 
(cluster profiling), penanganan data noise pada DBSCAN, serta interpretasi hasil segmentasi 500 
mahasiswa Program Studi Sistem Informasi untuk mendukung keputusan akademik. 
8.2 Syarat Kompetensi 
• 
Pemahaman pengoperasian dasar Orange Data Mining (menambahkan widget, menghubungkan 
saluran data, serta membaca Data Table dan Feature/Column Statistics). 
• 
Pemahaman konsep standardisasi data (Z-score / Standardize to μ=0, σ²=1) dan alasan penyamaan 
skala diperlukan pada algoritma berbasis jarak. 
• 
Pemahaman statistik deskriptif (rata-rata/mean dan standar deviasi) serta pembacaan grafik distribusi 
(Bar/Distributions, Scatter Plot, dan Box Plot). 
• 
Pemahaman konsep jarak Euclidean antarobjek pada ruang multidimensi. 
• 
Pemahaman perbedaan supervised learning (klasifikasi berlabel) dan unsupervised learning 
(pengelompokan tanpa label). 
8.3 Tujuan Praktikum 
1. Konsep Dasar: Mahasiswa mampu menjelaskan konsep clustering, ukuran jarak, centroid, dan 
dendrogram. 
2. Persiapan Fitur: Mahasiswa mampu memisahkan fitur dan meta attributes serta melakukan 
standardisasi data menggunakan widget Select Columns dan Preprocess. 
3. Evaluasi Jumlah Cluster: Mahasiswa mampu menentukan dan membandingkan jumlah cluster 
optimal menggunakan Silhouette Score pada widget k-Means serta pemotongan dendrogram. 
4. Implementasi Multi-Algoritma: Mahasiswa mampu mengimplementasikan K-Means, Hierarchical 
Clustering (linkage Ward), dan DBSCAN di kanvas Orange Data Mining. 
5. Profiling & Interpretasi: Mahasiswa mampu memvisualisasikan cluster, menyusun profil rata-rata 
tiap cluster menggunakan widget Group By, dan merumuskan tindak lanjut akademik.

<!-- page 2 -->
8.4 Dasar Teori dan Pemetaan Widget Orange 
Secara konseptual, algoritma clustering mengelompokkan objek sehingga kemiripan dalam satu cluster 
tinggi dan kemiripan antarcluster rendah. Berikut adalah pemetaan fungsi analisis Python pada modul ke 
dalam widget visual Orange Data Mining: 
Tahapan Analisis 
Konsep / Fungsi Python 
Widget & Pengaturan di Orange 
Memuat Dataset 
pd.read_csv() 
File atau CSV File Import (memuat 500 baris, 8 
kolom) 
Pemilihan Variabel 
df[fitur] (5 fitur numerik) 
Select Columns (Features: 5 variabel; Meta: nim, 
tahun_masuk, sks) 
Scaling Data 
StandardScaler() (μ=0, σ=1) 
Preprocess → Normalize Features (Standardize to 
μ=0, σ²=1) 
K-Means & Evaluasi K 
KMeans(n_clusters, n_init=10) 
k-Means (From 2 to 10, k-Means++, Re-runs=10) → 
pilih K=3 
Jumlah Anggota Cluster 
value_counts() 
Distributions (pilih variabel Cluster) 
Visualisasi Cluster 
sns.scatterplot() 
Scatter Plot (Axis X: ipk, Axis Y: lms/tugas/dll, Color: 
Cluster) 
Profil Cluster 
df.groupby('cluster').mean() 
Group By (Group by: Cluster, Aggregations: Mean) → 
Data Table 
Hierarchical Clustering 
linkage('ward') & dendrogram() 
Distances (Euclidean) → Hierarchical Clustering 
(Linkage: Ward) 
DBSCAN & Noise 
DBSCAN(eps=1.1, min_samples=5) 
DBSCAN → Select Columns → Impute (untuk 
distribusi) / Select Rows (is defined) 
Perbandingan Kualitas 
silhouette_score() 
Silhouette Plot (Grouping: Cluster, Distance: 
Euclidean) 
 
8.5 Tahapan Praktikum di Orange Data Mining 
Studi Kasus: Segmentasi Mahasiswa Program Studi Sistem Informasi 
Dataset dataset_akademik_mahasiswa.csv terdiri atas 500 mahasiswa dengan 8 atribut: nim (identitas), 
tahun_masuk, ipk (1,82–4,00), lms (aktivitas LMS jam/minggu), kehadiran (%), tugas (rata-rata nilai tugas), 
sks, dan praktikum (rata-rata nilai praktikum). 
A. Persiapan, Memuat Dataset, dan Eksplorasi Awal 
1. Buka Kanvas Orange: Buka aplikasi Orange Data Mining dan buat workflow baru. 
2. Muat Dataset: Tambahkan widget File (atau CSV File Import) dari kategori Data. Klik dua kali dan 
muat file dataset_akademik_mahasiswa.csv. 
3. Periksa Struktur Data: Hubungkan File ke widget Data Table dan Feature Statistics (atau Column 
Statistics) untuk memverifikasi terdapat 500 instances, 8 variabel, dan tidak ada missing value.

<!-- page 3 -->
B. Pemilihan Variabel dan Standardisasi (Scaling) 
1. Pisahkan Fitur dan Meta: Hubungkan File ke widget Select Columns (Data → Select Columns). 
2. Atur Kolom: Masukkan 5 variabel karakteristik akademik (ipk, lms, kehadiran, praktikum, tugas) ke 
kotak Features. Pindahkan nim, tahun_masuk, dan sks ke kotak Meta Attributes agar tidak ikut 
dihitung dalam jarak clustering namun tetap muncul saat inspeksi data. 
3. Standardisasi Fitur: Hubungkan Select Columns ke widget Preprocess (Data → Preprocess). Klik dua 
kali, seret Normalize Features ke panel kanan, lalu pilih opsi Standardize to μ=0, σ²=1 (setara 
StandardScaler). 
 
 
 
 
 
C. Penentuan Jumlah Cluster dan Implementasi K-Means 
1. Tambahkan Widget k-Means: Hubungkan output Preprocessed Data dari widget Preprocess ke 
widget k-Means (Unsupervised → k-Means). 
2. Konfigurasi Parameter: Klik dua kali k-Means, pilih Number of Clusters: From 2 to 10, Initialization: 
k-Means++, dan Re-runs: 10. 
3. Analisis Silhouette Scores: Amati daftar skor siluet di panel kanan. Skor tertinggi umumnya pada 
K=2, namun pilih dan klik baris K = 3 agar segmentasi terbagi menjadi tiga kelompok performa (rendah, 
menengah, tinggi) yang lebih operasional bagi program studi.

<!-- page 4 -->
4. Cek Distribusi Anggota: Hubungkan k-Means ke widget Distributions (Visualize → Distributions) dan 
pilih variabel Cluster untuk melihat jumlah mahasiswa pada C1, C2, dan C3. 
 
 
 
 
 
 
 
 
 
D. Visualisasi dan Penyusunan Profil Cluster K-Means 
1. Visualisasi Sebaran (Scatter Plot): Hubungkan k-Means ke widget Scatter Plot. Atur Axis X: ipk, Axis 
Y: lms, dan Color: Cluster. Duplikasi atau ubah Axis Y ke kehadiran, praktikum, dan tugas untuk melihat 
pola dari berbagai sudut pandang. 
2. Hitung Profil Rata-Rata Cluster: Hubungkan k-Means ke widget Group By (Data → Group By). Pada 
bagian Group by pilih Cluster, dan pada bagian Aggregations pilih ipk, lms, kehadiran, praktikum, serta 
tugas dengan fungsi agregasi Mean. 
3. Tampilkan Tabel Profil: Hubungkan Group By ke widget Data Table (1) untuk membaca nilai rata-
rata setiap variabel pada tiap cluster. 
 
 
Interpretasi hasil cluster K-Means berikut berdasarkan rata-rata profil cluster yang muncul pada Data 
Table (1): 
Cluster 
Label Performa 
Karakteristik Utama (Mean 
Variabel) 
Kebutuhan & Tindak Lanjut Prodi 
C1 / C2 / C3 
Performa Akademik 
Rendah 
Rata-rata IPK, LMS, kehadiran, 
tugas, dan praktikum paling rendah. 
Pendampingan belajar, konsultasi 
intensif dosen PA, pemantauan 
kehadiran. 
C1 / C2 / C3 
Performa Akademik 
Menengah 
IPK, kehadiran, dan tugas berada 
pada tingkat menengah; praktikum 
cukup baik. 
Penguatan pemahaman konseptual 
dan peningkatan keterlibatan 
aktivitas LMS.

<!-- page 5 -->
C1 / C2 / C3 
Performa Akademik 
Tinggi 
Rata-rata tertinggi pada seluruh 
atribut akademik (IPK, LMS, tugas, 
praktikum). 
Program pengayaan, asisten 
praktikum/tutor sebaya, kompetisi 
& riset. 
 
E. Perbandingan Algoritma: Hierarchical Clustering & DBSCAN 
Tahap 1. Agglomerative (Hierarchical) Clustering 
1. Hitung Matriks Jarak: Tarik cabang baru dari widget Preprocess ke widget Distances (Unsupervised 
→ Distances). Pastikan Distance Metric: Euclidean dan perbandingan antar Rows. 
     2. Bangun Dendrogram: Hubungkan Distances ke widget Hierarchical Clustering. Klik dua kali, atur 
Linkage: Ward, Klik radio button Top N : dan pastikan angkanya 3, hingga muncul 3 warna cabang 
berbeda di area dendrogram. Pada bagian Pruning, klik Max depth: lalu ubah angkanya menjadi 5 
atau 6 agar 500 data diringkas menjadi cabang-cabang utama saja tanpa harus menggulir (scroll) jauh 
ke bawah 
3. Profil Cluster Hierarchical: Hubungkan saluran Selected Data dari Hierarchical Clustering ke widget 
Group By (1) (Mean berdasarkan Cluster) dan Data Table (2). Bandingkan urutan nomor cluster dengan 
hasil K-Means. 
 
 
 
 
 
 
 
 
 
Tahap 2. DBSCAN dan Penanganan Noise 
1. Jalankan DBSCAN: Tarik cabang baru dari widget Preprocess ke widget DBSCAN. Atur Core point 
neighbors: 5, Neighborhood distance: 0,92 (atau sesuaikan titik siku pada grafik k-distance), Distance 
Metric: Euclidean, dan matikan centang Normalize features (karena data sudah distandardisasi di 
Preprocess). 
2. Ubah Status Kolom Cluster: Di Orange, data noise (label -1 di Python) disimpan sebagai missing 
value (?) pada Meta Attribute Cluster. Hubungkan DBSCAN ke Select Columns (1), lalu pindahkan 
Cluster dari Meta Attributes ke Features. 
3. Visualisasi Distribusi Termasuk Noise: Hubungkan Select Columns (1) ke widget Impute, pilih 
Cluster → As a distinct value (mengubah ? menjadi kategori Unknown/Noise), lalu hubungkan ke 
Distributions (1) untuk melihat perbandingan jumlah anggota cluster dan noise.

<!-- page 6 -->
F. Perbandingan Kualitas Cluster (Silhouette Plot) 
1. Siapkan Jalur Filter Noise DBSCAN: Untuk menghitung Silhouette Score DBSCAN hanya pada data 
valid (tanpa noise) seperti di modul, hubungkan Select Columns (1) ke widget Select Rows dengan 
kondisi: Cluster → is defined. 
 
 
2. Hubungkan ke Silhouette Plot: Buat tiga widget Silhouette Plot (Visualize → Silhouette Plot) dan 
hubungkan masing-masing ke: 
• 
Jalur 1: k-Means (K=3) → Silhouette Plot (K-Means)

<!-- page 7 -->
• 
Jalur 2: Hierarchical Clustering (Selected Data, K=3) → Silhouette Plot (HC) 
 
 
• 
Jalur 3: Select Rows (Matching Data DBSCAN) → Silhouette Plot (DBSCAN) 
 
 
3. Konfigurasi & Bandingkan Skor: Pada setiap widget Silhouette Plot, atur Distance: Euclidean dan 
Grouping: Cluster. Catat nilai Average Silhouette di pojok kiri bawah masing-masing widget.

<!-- page 8 -->
4. Tampilan Keseluruhan Workflow
