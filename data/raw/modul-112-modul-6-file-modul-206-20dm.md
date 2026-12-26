---
source: moodle-prac.labsi.web.id/course-112/modul-6-file-Modul_206_20DM.pdf
type: modul
course_id: 112
title: modul-6-file-Modul_206_20DM
pages: 13
---

# modul-6-file-Modul_206_20DM

<!-- page 1 -->
67 | H a l a m a n 
MODUL 6 
KLASIFIKASI : DECISION TREE CLASSIFIER DAN CROSS VALIDATION 
 
6.1 Deskripsi Praktikum 
Praktikum ini membahas klasifikasi menggunakan Decision Tree, yaitu model berbentuk pohon 
yang menghasilkan aturan klasifikasi dari data latih. Mahasiswa akan berlatih membangun 
Decision Tree Classifier menggunakan Scikit-learn, mulai dari menentukan fitur dan label, 
membagi data (train-test split), melatih model, memvisualisasikan pohon dan aturan klasifikasi, 
hingga mengevaluasi model menggunakan akurasi. Mahasiswa juga mempelajari gejala 
overfitting, melakukan pruning dengan membatasi kedalaman pohon (max_depth), dan 
menggunakan k-fold cross-validation untuk menilai kemampuan generalisasi model. Praktikum 
menggunakan kasus prediksi ketepatan waktu kelulusan mahasiswa Program Studi Sistem 
Informasi. Luaran praktikum berupa model klasifikasi pohon Keputusan, visualisasi pohon dan 
aturan klasifikasi, serta hasil evaluasi model berupa akurasi. 
6.2 Syarat Kompetensi 
1. Pemahaman dasar pengolahan data menggunakan Python (pandas), termasuk membaca 
dataset, memilih dan menghapus kolom, serta menampilkan DataFrame. 
2. Pemahaman konsep fitur dan label/target, serta kemampuan menentukan atribut yang 
layak dan tidak layak digunakan sebagai fitur (identifier dan atribut yang menyebabkan data 
leakage). 
3. Pemahaman bahwa dataset yang dimodelkan telah melalui tahap preprocessing, termasuk 
encoding atribut kategorikal menjadi numerik. 
4. Pemahaman dasar konsep pembagian data latih dan data uji serta alur pemodelan 
(membuat model, melatih, memprediksi, dan mengevaluasi) sebagaimana pada pemodelan 
regresi. 
5. Pemahaman dasar mengenai ukuran impurity sebagai parameter untuk menentukan atribut 
pemisah (splitting criteria) dalam pembentukan pohon keputusan. 
6. Kemampuan membuat grafik sederhana menggunakan matplotlib, termasuk mengatur 
ukuran gambar (figsize), judul, dan label. 
6.3 Tujuan Praktikum 
1. Mahasiswa mampu menjelaskan konsep klasifikasi dan struktur Decision Tree (root node, 
branch node, dan leaf node). 
2. Mahasiswa mampu membangun model Decision Tree Classifier menggunakan Scikit-learn 
dengan pembagian data latih dan data uji. 
3. Mahasiswa mampu memvisualisasikan Decision Tree dan membaca aturan klasifikasi yang 
dihasilkan. 
4. Mahasiswa mampu mengevaluasi model klasifikasi menggunakan akurasi.

<!-- page 2 -->
68 | H a l a m a n 
5. Mahasiswa mampu mengidentifikasi overfitting dan melakukan pruning dengan mengatur 
kedalaman pohon (max_depth). 
6. Mahasiswa mampu menggunakan k-fold cross-validation untuk menilai kemampuan 
generalisasi model dan menganalisis pengaruh kedalaman pohon terhadap kinerja model. 
6.4 Dasar Teori 
a. Klasifikasi 
Klasifikasi adalah teknik pemodelan pada supervised learning yang digunakan untuk memprediksi 
label atau kelas yang bersifat kategorikal berdasarkan sejumlah fitur. Contohnya adalah 
memprediksi apakah seorang mahasiswa akan lulus tepat waktu atau tidak tepat waktu 
berdasarkan IP semester awal, kehadiran, dan jumlah mata kuliah yang diulang. Berbeda dengan 
regresi yang memprediksi nilai numerik, klasifikasi memprediksi kategori. 
b. Decision Tree 
Pada tahun 1986, J.R. Quinlan mempublikasikan karya berjudul "Induction of Decision Trees" 
yang merangkum pendekatan untuk membentuk decision tree menggunakan machine learning. 
Decision Tree merupakan struktur menyerupai pohon yang digunakan untuk mengambil 
keputusan berdasarkan beberapa atribut, dengan setiap jalur (path) dari root node menuju leaf 
node dapat dipandang sebagai sebuah aturan klasifikasi (classification rule). Decision Tree terdiri 
atas tiga jenis node berikut. 
Jenis Node 
Penjelasan 
Root node 
Node paling atas yang menjadi titik awal pengambilan keputusan. 
Branch node 
Node yang berisi pengujian terhadap suatu atribut dan menghasilkan 
beberapa kemungkinan cabang. 
Leaf node 
Node paling akhir yang berisi class label atau keputusan yang 
dihasilkan oleh model. 
Decision Tree dibangun menggunakan data latih (training data). Data tersebut digunakan untuk 
menentukan atribut yang digunakan untuk melakukan split pada suatu node, nilai batas yang 
digunakan pada split, apakah proses pemisahan dilanjutkan atau dihentikan, serta class label 
yang diberikan pada setiap leaf node. Secara sederhana, algoritma Decision Tree Classifier 
sebagai berikut : 
1. Pohon dibentuk dengan cara top-down recursive divide-and-conquer. 
2. Pertama, seluruh data uji adalah root. 
3. Data dipartisi berdasarkan atribut terpilih. Pemilihan atribut menggunakan ukuran 
impurity. 
4. Kondisi Kondisi proses partisi berhenti, jika : 
a. Semua sampel data yang berada pada node yang sama memiliki kelas yang 
sama, atau; 
b. Tidak ada lagi atribut yang dipartisi, atau; 
c. Tidak ada lagi himpunan data yang dipartisi.

<!-- page 3 -->
69 | H a l a m a n 
Decision Tree dapat menangani atribut kategorikal maupun numerik. Namun, pada implementasi 
Scikit-learn, atribut kategorikal tetap perlu direpresentasikan dalam bentuk numerik (misalnya 
melalui encoding) sebelum digunakan. 
c. Kriteria Pemisahan (Split) 
Pada setiap node, algoritma memilih atribut dan nilai batas yang menghasilkan pemisahan data 
paling baik, yaitu yang membuat kelas pada node anak semakin seragam (murni). Ukuran 
ketidakmurnian yang umum digunakan adalah entropy dan gini. 
Ukuran 
Rumus 
Penjelasan 
Entropy 
Entropy(S) = − Σ pi · log2(pi) 
pi adalah proporsi data pada kelas 
ke-i. Bernilai 0 jika seluruh data 
berada pada satu kelas dan 
maksimum 1 pada dua kelas jika 
kelas terbagi sama banyak. 
Information Gain 
IG(S, A) = Entropy(S) − Σ (|Sv| / |S|) 
· Entropy(Sv) 
Penurunan entropy setelah data 
dipisah berdasarkan atribut A. 
Atribut dengan information gain 
terbesar dipilih sebagai split. 
Gini 
Gini(S) = 1 − Σ pi² 
Alternatif ukuran ketidakmurnian; 
bernilai 0 jika data seragam. 
Merupakan kriteria bawaan (default) 
pada Scikit-learn. 
 
Pada praktikum ini digunakan parameter criterion='entropy' pada DecisionTreeClassifier. 
d. Pembagian Data dan Parameter stratify 
Seperti pada pemodelan regresi, dataset dibagi menjadi data latih dan data uji menggunakan 
train_test_split(). Pada kasus klasifikasi, kelas label sering tidak seimbang sehingga pembagian 
acak dapat menghasilkan data uji dengan proporsi kelas yang jauh berbeda dari data aslinya. 
Parameter stratify=y memastikan proporsi kelas pada data latih dan data uji tetap sama dengan 
proporsi pada dataset asli. 
e. Evaluasi Model Klasifikasi 
Evaluasi model dilakukan menggunakan metrik akurasi. Akurasi adalah metrik yang mengukur 
hasil prediksi pada data uji dengan menghitung proporsi seluruh prediksi benar. Rumus akurasi 
sebagai berikut : 
𝐴𝑘𝑢𝑟𝑎𝑠𝑖 = 𝐽𝑢𝑚𝑙𝑎ℎ 𝑝𝑟𝑒𝑑𝑖𝑘𝑠𝑖 𝑏𝑒𝑛𝑎𝑟
𝑇𝑜𝑡𝑎𝑙 𝑑𝑎𝑡𝑎 𝑢𝑗𝑖
 𝑥 100% 
f. Overfitting, Underfitting, dan Generalization 
Generalization adalah kemampuan model memprediksi data baru yang belum pernah dilihat saat 
pelatihan dengan baik. Overfitting terjadi ketika model terlalu menyesuaikan diri dengan data latih 
(termasuk noise dan kebetulan pada data tersebut) sehingga akurasi pada data latih sangat tinggi

<!-- page 4 -->
70 | H a l a m a n 
tetapi akurasi pada data uji jauh lebih rendah. Sebaliknya, underfitting terjadi ketika model terlalu 
sederhana sehingga akurasi pada data latih maupun data uji sama-sama rendah. Decision Tree 
dengan kedalaman maksimal cenderung terus memisahkan data hingga setiap leaf node 
menghasilkan akurasi latih 100% dan rentan mengalami overfitting. 
g. Pruning dan Kedalaman Pohon 
Pruning adalah upaya menyederhanakan pohon agar tidak terlalu kompleks. Pada praktikum ini 
pruning dilakukan dengan membatasi penambahan branch pohon sejak awal (pre-pruning), yaitu 
menentukan parameter max_depth sebagai kedalaman maksimum pohon. Nilai max_depth yang 
terlalu kecil dapat menyebabkan underfitting, sedangkan nilai yang terlalu besar (atau None, yaitu 
tanpa batas) dapat menyebabkan overfitting. Nilai yang tepat ditentukan dengan 
membandingkan akurasi data latih, akurasi data uji, dan hasil cross-validation pada beberapa nilai 
max_depth. 
h. K-Fold Cross-Validation 
Akurasi yang dihitung dari satu kali pembagian data latih dan data uji dapat tidak stabil, terutama 
jika data uji sedikit. K-fold cross-validation mengatasi hal tersebut dengan membagi data menjadi 
k bagian (fold) yang sama besar. Model dilatih dan diuji sebanyak k kali; pada setiap putaran satu 
fold digunakan sebagai data uji dan k−1 fold lainnya sebagai data latih. Hasil akhirnya berupa k 
nilai akurasi beserta rata-ratanya yang memberikan estimasi kemampuan generalisasi yang lebih 
andal. Pada Scikit-learn, cross-validation dilakukan menggunakan fungsi cross_val_score(), yang 
melatih ulang model pada setiap fold sehingga hanya pengaturan parameter model (misalnya 
max_depth) yang berpengaruh. 
i. Fungsi pada Scikit-learn 
Fungsi/Atribut 
Deskripsi 
DecisionTreeClassifier() 
Membuat model Decision Tree untuk klasifikasi. 
Parameter yang digunakan: criterion, max_depth, dan 
random_state. 
tree.plot_tree() 
Menampilkan visualisasi Decision Tree dalam bentuk 
grafik. 
tree.export_text() 
Mengekstrak aturan klasifikasi dari Decision Tree dalam 
bentuk teks. 
model.get_depth(), 
model.get_n_leaves() 
Menampilkan kedalaman pohon dan jumlah leaf node. 
accuracy_score(y_true, y_pred) 
Menghitung akurasi. 
precision_score(), recall_score() 
Menghitung presisi dan recall; parameter pos_label 
menentukan kelas positif. 
confusion_matrix(), 
ConfusionMatrixDisplay() 
Membuat dan menampilkan confusion matrix. 
cross_val_score(model, X, y, cv=5) Menghitung skor model menggunakan k-fold cross-
validation (k = cv).

<!-- page 5 -->
71 | H a l a m a n 
6.5 Tahapan Praktikum 
Praktikum ini menggunakan dataset cleaned_dataset_alumni.csv, yaitu data sintetis 100 alumni 
Program Studi Sistem Informasi yang telah melalui tahap preprocessing (dataset yang sama 
dengan praktikum Exploratory Data Analysis). Kasus yang diselesaikan adalah memprediksi 
apakah seorang mahasiswa akan lulus tepat waktu atau tidak tepat waktu (label Kelulusan). 
A. Persiapan dan Import Library 
Import seluruh library yang dibutuhkan pada praktikum ini. 
 
B. Memuat dan Mengenali Dataset 
1. Baca dataset dan tampilkan lima baris pertamanya. Sesuaikan path file dataset dengan lokasi 
file dataset anda. 
 
2. Periksa tipe data dan dimensi dataset. Hasil kode menunjukkan dataset terdiri atas 100 baris 
dan 14 kolom. 
 
C. Menentukan Fitur dan Label 
Tentukan fitur (X) dan label (y). Atribut NIM, Tahun_Masuk, IPK_Lulus, dan Kelulusan dikeluarkan 
dari fitur, sedangkan Kelulusan digunakan sebagai label.

<!-- page 6 -->
72 | H a l a m a n 
Beberapa atribut tidak digunakan sebagai fitur dengan pertimbangan NIM merupakan identifier, 
sedangkan IPK_Lulus baru diketahui setelah mahasiswa lulus sehingga dapat menyebabkan data 
leakage. 
Hasilnya, 
X 
berisi 
10 
fitur: 
IP_Sem1, 
IP_Sem2, 
IP_Sem3, 
Kehadiran, 
MK_Mengulang_Sem3, 
Cuti_encoded, 
ukt_map_encoded, 
Jalur_Masuk_mandiri, 
Jalur_Masuk_prestasi, dan Jalur_Masuk_tes. 
D. Train-Test Split 
Bagi dataset dengan proporsi 80% data latih dan 20% data uji. Hasilnya terdapat 80 data latih 
dan 20 data uji. 
 
E. Pemodelan Decision Tree Classifier 
Buat model Decision Tree dengan criterion='entropy', latih menggunakan data latih, lakukan 
prediksi pada data uji, lalu susun tabel perbandingan label aktual dan label prediksi.

<!-- page 7 -->
73 | H a l a m a n 
Contoh hasil (11 baris pertama).  
Tabel menunjukkan terdapat dua data yang salah diprediksi, yaitu data dengan indeks 0 dan 18. 
 
F. Visualisasi Model dan Aturan 
Tampilkan Decision Tree yang terbentuk beserta aturan klasifikasinya dalam bentuk teks. Setiap 
kotak pada gambar memuat kondisi split, nilai entropy, jumlah data (samples), jumlah data pada 
tiap kelas (value), dan kelas mayoritas (class); warna menunjukkan kelas mayoritas pada node 
tersebut. Selain itu, tampilkan kedalaman pohon dan jumlah leaf node untuk mengetahui 
kompleksitas model.

<!-- page 8 -->
74 | H a l a m a n 
 
Gambar 6.1 Decision Tree Tanpa Pruning 
Atribut pada root node (IP_Sem2) merupakan atribut yang paling baik memisahkan kedua kelas 
pada data latih. 
Contoh hasil aturan klasifikasi (sebagian): 
 
Gambar 6.2 Aturan Tanpa Pruning 
Setiap baris merupakan kondisi pengujian atribut, tingkat indentasi menunjukkan kedalaman 
node, dan baris berawalan class: merupakan leaf node. Aturan pada Gambar 6.2 dibaca sebagai: 
jika IP_Sem2 > 3,65 maka mahasiswa diprediksi lulus tepat waktu.

<!-- page 9 -->
75 | H a l a m a n 
Contoh hasil kedalaman pohon dan jumlah leaf node 
 
G. Evaluasi Model 
Hitung performa model dengan menggunakan metrik akurasi. Akurasi model yang dihasilkan 
menggunakan fungsi accuracy_score memiliki rentang nilai 0-1. Hasil 0 menunjukkan tidak ada 
data yang diprediksi benar dan 1 menunjukkan semua data diprediksi benar. Agar hasil akurasi 
dinyatakan dalam persen, maka nilai accuracy dikalikan dengan 100. 
 
Dari 20 data uji, 18 data diprediksi dengan benar, sedangkan 2 data salah diprediksi. Hasil ini 
menghasilkan akurasi 18/20 = 0,90, atau 90%. Hasil akurasi 90%, menunjukkan bahwa 90% data 
uji diprediksi dengan benar oleh model.  
H. Eksperimen Overfitting dengan Pruning 
Pohon pada langkah sebelumnya dibiarkan bertambah cabangnya hingga mencapai kedalaman 
maksimal. Pada bagian ini dilakukan pruning dengan menentukan parameter max_depth untuk 
mengatur kedalaman pohon, kemudian diamati hubungannya dengan underfitting, overfitting, 
dan generalization. 
1. Model dengan max_depth = 4 
Bangun model dengan kedalaman maksimum 4, lalu bandingkan akurasi data latih dan data uji 
serta visualisasi pohonnya.

<!-- page 10 -->
76 | H a l a m a n 
 
Gambar 6.3 Decision Tree dengan max_depth = 4

<!-- page 11 -->
77 | H a l a m a n 
2. Mencoba Beberapa Kombinasi max_depth 
Latih model dengan beberapa nilai max_depth (nilai None berarti pohon memiliki kedalaman 
maksimal), lalu catat akurasi data latih dan data uji pada setiap kedalaman. 
 
Contoh hasil tabel perbandingan performa model berdasarkan max_depth  
 
Berdasarkan hasil perbandingan performa model dapat diketahui bahwa model yang paling 
kompleks belum tentu paling baik performanya dari sisi akurasi prediksi. Model pohon dengan 
kedalaman 1 cenderung mengalami undefitting dimana akurasi prediksi data latih dan data ujinya

<!-- page 12 -->
78 | H a l a m a n 
rendah dibandingkan model lain. Model yang kedalamannya tidak dibatasi mampu mempelajari 
data latih dengan baik, ditunjukkan dengan akurasi train 100% , namun akurasi data ujinya 
menurun ke 90%. Ini menunjukkan bahwa model pohon dengan kedalaman maksimal 
terindisikasi overfitting. Sedangkan, model dengan kedalaman 4, menunjukkan akurasi prediksi 
yang paling baik yaitu 100%. 
I. K-Fold Cross-Validation 
Pada k-fold cross-validation, model diuji beberapa kali menggunakan bagian data yang berbeda. 
Pada praktikum ini digunakan k = 5 sehingga data dibagi menjadi 5 fold dan model dilatih serta 
diuji sebanyak 5 kali. 
 
Gambar 6.4 Ilustrasi K-Fold Cross-Validation (Sumber: KDnuggets) 
Hitung akurasi pada setiap fold menggunakan cross_val_score() terhadap seluruh data (X dan 
y), baik untuk model tanpa pruning maupun model dengan max_depth = 4, agar kemampuan 
generalisasi keduanya dapat dibandingkan.

<!-- page 13 -->
79 | H a l a m a n 
Contoh hasil: 
 
Pada pembagian tunggal sebelumnya, akurasi uji seluruh kedalaman sama (90%) karena data uji 
hanya 20 data. Hasil cross-validation memperlihatkan perbedaan yang lebih jelas: model tanpa 
pruning memiliki akurasi rata-rata 0,74, lebih rendah dibandingkan model dengan max_depth = 
4 yang mencapai 0,83. Hal ini menunjukkan bahwa pohon yang lebih sederhana memiliki 
kemampuan generalisasi yang lebih baik pada dataset ini. 
J. Prediksi Data Baru 
Buat data seorang mahasiswa baru, lalu prediksi ketepatan waktu kelulusannya menggunakan 
model_tree. 
 
Contoh hasil: 
 
Mahasiswa dengan profil tersebut diprediksi lulus tidak tepat waktu.
