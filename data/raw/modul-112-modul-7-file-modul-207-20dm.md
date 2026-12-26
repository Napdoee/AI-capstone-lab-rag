---
source: moodle-prac.labsi.web.id/course-112/modul-7-file-MODUL_207_20DM.pdf
type: modul
course_id: 112
title: modul-7-file-MODUL_207_20DM
pages: 11
---

# modul-7-file-MODUL_207_20DM

<!-- page 1 -->
MODUL 7 
METODE ENSEMBLE DAN PERBANDINGAN MODEL 
Implementasi Visual Workflow Menggunakan Orange Data Mining 
7.1 Deskripsi Praktikum 
Praktikum ini membahas metode ensemble, yaitu pendekatan yang menggabungkan beberapa model 
untuk menghasilkan prediksi yang lebih akurat dan stabil dibandingkan model tunggal. Mahasiswa akan 
membangun dan membandingkan model Decision Tree (baseline), Random Forest (pengembangan 
Bagging), AdaBoost (boosting), dan Stacking menggunakan alur kerja visual (workflow) pada aplikasi Orange 
Data Mining, kemudian mengevaluasinya menggunakan confusion matrix, presisi, recall, F1-score, dan ROC-
AUC. Praktikum juga membahas class imbalance serta cara memilih dan menjustifikasi model terbaik 
berdasarkan metrik evaluasi yang sesuai dengan tujuan. Praktikum menggunakan kasus prediksi ketepatan 
waktu kelulusan mahasiswa Program Studi Sistem Informasi dengan luaran berupa hasil perbandingan 
model berdasarkan metrik evaluasi dan feature importance. 
7.2 Syarat Kompetensi 
1. Kemampuan membangun, melatih, dan memprediksi menggunakan widget Tree pada Orange Data 
Mining serta memahami pengaturan maximal tree depth. 
2. Pemahaman pembagian data latih dan data uji (train-test split) menggunakan widget Data Sampler 
serta k-fold cross-validation pada widget Test and Score, termasuk penerapan stratified sampling. 
3. Pemahaman confusion matrix beserta komponen TP, FP, FN, dan TN, serta perhitungan akurasi, 
presisi, dan recall. 
4. Pemahaman overfitting dan generalisasi, serta kemampuan membaca selisih akurasi cross-validation 
data latih dan akurasi data uji. 
5. Pemahaman bahwa proses preprocessing atau scaling dilakukan pada alur pelatihan agar tidak terjadi 
data leakage. 
6. Kemampuan membaca visualisasi grafik kurva ROC, pohon keputusan (Tree Viewer), dan tabel hasil 
evaluasi pada widget Test and Score. 
7.3 Tujuan Praktikum 
1. Mahasiswa mampu menjelaskan konsep ensemble learning serta perbedaan bagging, boosting, dan 
stacking. 
2. Mahasiswa mampu membangun alur kerja (workflow) model Decision Tree, Random Forest, 
AdaBoost, dan Stacking menggunakan Orange Data Mining. 
3. Mahasiswa mampu menampilkan dan menafsirkan feature importance serta visualisasi pohon 
keputusan. 
4. Mahasiswa mampu mengevaluasi model klasifikasi menggunakan confusion matrix, akurasi (CA), 
presisi, recall, F1-score, dan ROC-AUC.

<!-- page 2 -->
5. Mahasiswa mampu mengidentifikasi class imbalance dan memahami dampaknya terhadap pemilihan 
metrik evaluasi. 
6. Mahasiswa mampu membandingkan beberapa model secara eksperimen dan menentukan model 
terbaik berdasarkan metrik evaluasi. 
7.4 Dasar Teori 
a. Ensemble Learning 
Ensemble learning adalah pendekatan yang menggabungkan prediksi dari beberapa model (disebut base 
model atau weak learner) untuk menghasilkan satu prediksi akhir yang lebih baik daripada prediksi satu 
model tunggal. Sebuah Decision Tree tunggal mudah berubah bentuk apabila data latih berubah sedikit 
(variance tinggi) sehingga cenderung overfitting. Dengan menggabungkan banyak model, kekurangan 
masing-masing model dapat saling menutupi. 
Pendekatan 
Cara Kerja 
Tujuan Utama 
Bagging 
Banyak model dilatih secara independen pada sampel 
data hasil pengambilan acak dengan penggantian 
(bootstrap), prediksi digabung dengan majority vote. 
Mengurangi variance 
(kestabilan model). 
Boosting 
Model dilatih secara berurutan; setiap model berikutnya 
lebih memperhatikan data yang salah diprediksi oleh 
model sebelumnya. 
Mengurangi bias (mengubah 
weak learner menjadi strong 
learner). 
Stacking 
Beberapa model dasar berbeda jenis dilatih, lalu 
prediksinya dijadikan fitur untuk melatih sebuah meta-
model (aggregator). 
Menggabungkan kekuatan 
berbagai jenis model. 
 
b. Bagging dan Random Forest 
Bootstrap Aggregation (bagging) diperkenalkan oleh Leo Breiman pada pertengahan 1990-an. Data latih 
diambil secara acak dengan penggantian (with replacement) untuk membentuk beberapa bootstrap sample 
(rata-rata sekitar 63% objek unik dari data asli muncul pada setiap sampel). Satu model dilatih pada setiap 
sampel, lalu digabung dengan majority vote. Random Forest merupakan variasi dari bagging yang 
mempertimbangkan sebagian variabel secara acak pada setiap split pohon sehingga korelasi antar pohon 
menjadi rendah dan lebih efektif mengurangi variance. Pada Orange Data Mining, pendekatan berbasis 
bagging ini diwakili secara langsung oleh widget Random Forest. 
c. Boosting dan AdaBoost 
Freund dan Schapire (1995) memperkenalkan konsep boosting melalui algoritma AdaBoost. Konsep 
utamanya adalah menggabungkan model-model secara berurutan (sequential) sehingga setiap model 
berikutnya memberi bobot lebih besar pada data yang salah diprediksi oleh model sebelumnya. Boosting

<!-- page 3 -->
mengubah weak learner (misalnya decision stump, yaitu Decision Tree dengan kedalaman maksimal 1) 
menjadi strong learner. 
d. Stacking 
Pada stacking, tahap awal (level 0) melatih beberapa base model dari jenis yang berbeda, misalnya Random 
Forest, Gradient Boosting, k-Nearest Neighbors (kNN), dan Support Vector Machine (SVM). Pada level 1, 
nilai prediksi base model digunakan sebagai fitur untuk melatih meta-model atau aggregator (pada 
praktikum ini menggunakan Logistic Regression). Pada Orange, model berbasis jarak seperti kNN dan SVM 
secara internal melakukan normalisasi skala fitur selama proses validasi sehingga aman dari data leakage. 
e. Feature Importance 
Model berbasis pohon mengukur kontribusi relatif setiap fitur dalam menurunkan ketidakmurnian 
(impurity) pada seluruh split berdasarkan nilai Gini atau information gain. Pada Orange, peringkat 
kepentingan fitur ini dapat diamati melalui widget Rank (menggunakan skor Gini) dan struktur 
percabangannya dapat diperiksa langsung menggunakan Tree Viewer. Fitur yang tidak digunakan pada split 
mana pun tidak berkontribusi dalam pembentukan keputusan pohon. 
f. Metrik Evaluasi Klasifikasi & Kurva ROC-AUC 
Pada klasifikasi dua kelas, salah satu kelas ditetapkan sebagai kelas positif. Pada praktikum ini kelas positif 
adalah 'tidak tepat waktu' karena tujuan sistem peringatan dini adalah mendeteksi mahasiswa yang 
berisiko terlambat lulus. 
Metrik 
Rumus 
Interpretasi 
Akurasi (CA) 
(TP + TN) / (TP + TN + FP + FN) 
Proporsi seluruh prediksi yang benar. 
Presisi (Prec) 
TP / (TP + FP) 
Dari seluruh data yang diprediksi positif, proporsi 
yang benar-benar positif. 
Recall 
TP / (TP + FN) 
Dari seluruh data yang sebenarnya positif, 
proporsi yang berhasil terdeteksi. 
F1-score 
2 x Presisi x Recall / (Presisi + Recall) 
Rata-rata harmonik presisi dan recall; bernilai 
tinggi hanya jika keduanya tinggi. 
 
Kurva ROC (Receiver Operating Characteristic) menggambarkan hubungan antara True Positive Rate (TPR = 
Recall) dan False Positive Rate (FPR = FP / (FP + TN)) pada berbagai nilai ambang batas probabilitas. AUC 
(Area Under the Curve) adalah luas area di bawah kurva ROC. Nilai AUC = 0,5 setara dengan menebak 
secara acak, sedangkan nilai mendekati 1,0 menunjukkan kemampuan pemisahan kelas yang sangat baik.

<!-- page 4 -->
g. Widget pada Orange Data Mining 
Widget 
Kategori 
Deskripsi 
File 
Data 
Memuat dataset dari file eksternal (.csv, .xlsx, dll.) ke dalam kanvas. 
Select Columns 
Data 
Menentukan peran atribut sebagai Features, Target, atau Ignored 
(diabaikan). 
Data Sampler 
Data 
Membagi dataset menjadi data latih (Data Sample) dan data uji 
(Remaining Data). 
Rank 
Data 
Menghitung skor kepentingan fitur (feature importance) berdasarkan 
Gini, Gain Ratio, dll. 
Tree 
Model 
Membangun model klasifikasi Decision Tree (dapat diatur maximal 
tree depth). 
Random Forest 
Model 
Membangun model ensemble berbasis bagging dari sejumlah pohon 
acak. 
AdaBoost 
Model 
Membangun model ensemble boosting secara berurutan dari base 
estimator. 
Stacking 
Model 
Menggabungkan beberapa model dasar (Learners) menggunakan 
satu meta-model (Aggregator). 
Test and Score 
Evaluate 
Melatih dan mengevaluasi model menggunakan Cross Validation 
maupun Test Data. 
Confusion Matrix 
Evaluate 
Menampilkan matriks perbandingan kelas aktual dan kelas prediksi 
(TP, FN, FP, TN). 
ROC Analysis 
Evaluate 
Menampilkan visualisasi kurva ROC untuk membandingkan performa 
antar model. 
Tree Viewer 
Visualize 
Menampilkan visualisasi struktur percabangan pohon keputusan dari 
widget Tree.

<!-- page 5 -->
7.5 Tahapan Praktikum 
Praktikum ini menggunakan dataset cleaned_dataset_alumni.csv, yaitu data sintetis 100 alumni Program 
Studi Sistem Informasi yang telah melalui tahap preprocessing. Kasus yang diselesaikan adalah memprediksi 
ketepatan waktu kelulusan mahasiswa (label Kelulusan) dengan kelas positif 'tidak tepat waktu'. 
A. Persiapan Data dan Penentuan Fitur/Label 
1. Buka aplikasi Orange Data Mining dan buat lembar kerja (workflow) baru. 
2. Tambahkan widget File (kategori Data), klik dua kali, lalu muat dataset cleaned_dataset_alumni.csv. 
 
3. Tambahkan widget Select Columns (kategori Data), lalu tarik garis sambungan dari File ke Select 
Columns (Data -> Data). 
4. Klik dua kali widget Select Columns dan atur peran variabel (role) agar tidak terjadi data leakage: 
pindahkan Kelulusan ke kotak Target; pindahkan NIM, Tahun_Masuk, dan IPK_Lulus ke kotak Ignored; 
serta pastikan 10 fitur lainnya berada di kotak Features. 
 
Gambar 7.1 Pengaturan Fitur dan Target pada Widget Select Columns

<!-- page 6 -->
B. Pembagian Data (Train-Test Split) 
1. Tambahkan widget Data Sampler (kategori Data), lalu sambungkan dari Select Columns (Data -> Data). 
2. Klik dua kali Data Sampler, pilih metode Fixed proportion of data dan atur proporsinya menjadi 80% 
(80 data latih dan 20 data uji). 
3. Centang Replicable (deterministic) sampling (setara random_state=42) dan Stratify sample (when 
possible) (setara stratify=y), lalu klik tombol Sample Data. 
 
Gambar 7.2 Konfigurasi Train-Test Split 80:20 pada Widget Data Sampler 
C. Decision Tree (Baseline) dan Feature Importance 
1. Tambahkan widget Rank (kategori Data), tarik garis sambungan dari Data Sampler ke Rank. Klik dua 
kali garis sambungannya dan pastikan hubungkan kotak Data Sample -> Data. Buka Rank dan centang 
metode Gini decrease. 
 
 
 
 
 
2. Tambahkan dua widget Tree (kategori Model), lalu sambungkan dengan widget data sampler 
sebelumnya. Klik kanan masing-masing widget tree tersebut, pilih Rename, dan beri nama DTC 
(Baseline) dan DTC 1 Depth, serta klik dua kali dan ubah juga nama di dalam widgetnya . Biarkan

<!-- page 7 -->
pengaturan parameter standar tanpa membatasi kedalaman pohon pada baseline dan ubah limit the 
maximal tree di dtc 1 depth jadi 1 
 
3. Tambahkan widget Tree Viewer (kategori Visualize), lalu tarik garis sambungan dari DTC (Baseline) ke 
Tree Viewer (Tree -> Tree).  
 
 
 
 
 
 
 
 
 
 
 
Gambar 7.3 Widget Tree Viewer dan Visualisasi Decision Tree 
D. Random Forest 
1. Tambahkan widget Random Forest (kategori Model) ke kanvas. Bagian input kiri (belakang) dibiarkan 
kosong. 
2. Klik dua kali widget Random Forest, atur Number of trees = 50, dan centang Replicable training.

<!-- page 8 -->
Gambar 7.4 Konfigurasi Parameter Random Forest (50 Trees) 
E. Boosting (Decision Stump vs AdaBoost) 
1. Tambahkan widget AdaBoost (kategori Model) dan biarkan input kiri (belakang) kosong. Klik dua kali 
AdaBoost, atur Base estimator = Tree, dan Number of estimators = 100. 
 
Gambar 7.5 Konfigurasi Parameter AdaBoost (100 Estimators) 
F. Stacking 
1. Siapkan 4 Base Model (Level 0) dengan menambahkan empat widget baru ke kanvas (input kiri 
masing-masing dibiarkan kosong): Random Forest (Number of trees = 10), Gradient Boosting (Number of 
trees = 10), kNN (Number of neighbors = 3), dan SVM (Kernel = Linear). 
2. Tambahkan widget Logistic Regression (kategori Model) sebagai meta-model dan widget Stacking 
(kategori Model). 
3. Tarik garis dari masing-masing ke-4 base model menuju input kiri (belakang) widget Stacking pada 
saluran Learners.

<!-- page 9 -->
4. Tarik garis dari Logistic Regression menuju input kiri (belakang) widget Stacking, lalu klik dua kali garis 
tersebut dan ubah salurannya ke Aggregator. 
 
Gambar 7.6 Arsitektur Sambungan Base Models dan Aggregator pada Stacking 
G. Pengujian Model (Cross-Validation dan Data Uji) 
1. Tambahkan widget Test and Score (kategori Evaluate). 
2. Hubungkan Data: Tarik garis dari Data Sampler menuju input kiri Test and Score. Klik dua kali garis 
penghubungnya (Edit Links) dan pastikan kedua saluran terhubung: Data Sample -> Data (80 data latih) 
dan Remaining Data -> Test Data (20 data uji). 
3. Hubungkan Model: Tarik garis dari output kanan kelima model (DTC (Baseline), DTC 1 Depth, Random 
Forest, AdaBoost, dan Stacking) menuju input kiri Test and Score (Learner -> Learner). 
4. Buka Test and Score, atur Evaluation results for target ke 'tidak tepat waktu'. Pilih Cross validation (5 
folds, Stratified) untuk mencatat skor CA data latih, lalu pindah ke Test on test data untuk mencatat 
AUC, CA, F1, Prec, dan Recall data uji. 
 
 
 
 
 
Gambar 7.7 Hasil Perbandingan Metrik Evaluasi Seluruh Model pada Test and Score

<!-- page 10 -->
H. Confusion Matrix dan Kurva ROC 
1. Tambahkan widget Confusion Matrix (kategori Evaluate) dan sambungkan dari Test and Score 
(Evaluation Results -> Evaluation Results). Klik dua kali lalu pilih masing-masing model di panel kiri untuk 
melihat jumlah TP, FN, FP, dan TN. 
 
 
 
 
 
 
 
 
Gambar 7.8 Confusion Matrix Hasil Prediksi Data Uji 
2. Tambahkan widget ROC Analysis (kategori Evaluate) dan sambungkan dari Test and Score 
(Evaluation Results -> Evaluation Results). Klik dua kali, pastikan Target diatur ke 'tidak tepat 
waktu', dan amati perbandingan kurva ROC kelima model. 
 
 
Gambar 7.9 Perbandingan Kurva ROC Kelima Model pada Widget ROC Analysis

<!-- page 11 -->
I. Keseluruhan Alur Kerja (Workflow) dan Perbandingan Akhir 
Pastikan seluruh widget pada kanvas Orange telah terhubung secara utuh dari tahap pemuatan data hingga 
evaluasi akhir, kemudian tempelkan tangkapan layar keseluruhan kanvas pada kotak di bawah ini. 
 
 
Gambar 7.10 Rangkaian Lengkap Workflow Praktikum Modul 7 pada Orange Data Mining
