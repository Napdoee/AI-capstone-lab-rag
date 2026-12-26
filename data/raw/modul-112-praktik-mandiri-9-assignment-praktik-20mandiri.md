---
source: moodle-prac.labsi.web.id/course-112/praktik-mandiri-9-assignment-Praktik_20Mandiri.pdf
type: modul
course_id: 112
title: praktik-mandiri-9-assignment-Praktik_20Mandiri
pages: 20
---

# praktik-mandiri-9-assignment-Praktik_20Mandiri

<!-- page 1 -->
128 | H a l a m a n 
MODUL 9 
DEEP LEARNING DASAR 
9.1 Deskripsi Praktikum 
Praktikum ini mengenalkan deep learning melalui dua arsitektur jaringan saraf tiruan dasar, yaitu 
Multilayer Perceptron (MLP) dan Convolutional Neural Network (CNN), untuk klasifikasi citra 
menggunakan TensorFlow/Keras. Mahasiswa akan membangun, melatih, dan mengevaluasi 
model MLP dan CNN pada dataset Fashion-MNIST dengan kasus pengenalan produk fashion 
berdasarkan gambar. Kegiatan meliputi persiapan data citra (normalisasi dan bentuk input), 
pendefinisian arsitektur, proses pelatihan (epoch, batch size, dan validation split), evaluasi model 
(akurasi latih, validasi, dan uji, confusion matrix, serta akurasi per kelas), analisis contoh prediksi 
benar dan salah, serta pengaruh jumlah epoch dan perbandingan kinerja MLP dan CNN. 
9.2 Syarat Kompetensi 
1. Kemampuan menggunakan Python dan NumPy, termasuk array multidimensi, atribut 
shape, reshape, indexing, dan operasi aritmetika pada array. 
2. Kemampuan menggunakan pandas untuk menampilkan DataFrame dan matplotlib untuk 
membuat grafik serta menampilkan gambar (plot, subplot, dan imshow). 
3. Pemahaman supervised learning (fitur dan label, data latih dan data uji) serta overfitting, 
termasuk kemampuan membaca selisih akurasi data latih dan data uji. 
4. Pemahaman evaluasi klasifikasi, yaitu akurasi, confusion matrix, dan akurasi per kelas 
(recall). 
5. Pemahaman dasar matematika yang digunakan pada jaringan saraf, yaitu penjumlahan 
berbobot, fungsi eksponen, dan konsep gradien (turunan) secara konseptual. 
9.3 Tujuan Praktikum 
1. Mahasiswa mampu menjelaskan konsep deep learning, neuron, layer, fungsi aktivasi (ReLU 
dan softmax), serta proses pelatihan (loss, optimizer, dan backpropagation). 
2. Mahasiswa mampu menyiapkan data citra untuk jaringan saraf melalui normalisasi nilai 
piksel serta pengaturan bentuk input untuk MLP dan CNN. 
3. Mahasiswa mampu membangun dan melatih model MLP menggunakan TensorFlow/Keras. 
4. Mahasiswa mampu membangun dan melatih model CNN yang terdiri atas lapisan konvolusi 
dan pooling. 
5. Mahasiswa mampu mengevaluasi model deep learning menggunakan learning curve, 
akurasi, confusion matrix, akurasi per kelas, serta contoh prediksi benar dan salah. 
6. Mahasiswa mampu membandingkan kinerja MLP dan CNN serta menganalisis pengaruh 
jumlah epoch terhadap kinerja model.

<!-- page 2 -->
129 | H a l a m a n 
9.4 Dasar Teori 
a. Deep Learning dan Artificial Neural Network 
Deep learning adalah cabang machine learning yang menggunakan Artificial Neural Network 
(ANN) dengan banyak lapisan (deep) untuk mempelajari representasi data secara bertahap. 
Pada machine learning konvensional seperti Decision Tree, fitur umumnya disiapkan secara 
manual. Pada deep learning, fitur dipelajari secara otomatis (feature learning) dari data mentah; 
pada citra misalnya lapisan awal mempelajari tepi dan garis, sedangkan lapisan yang lebih dalam 
mempelajari bentuk yang lebih kompleks. Deep learning sangat sesuai untuk data tidak 
terstruktur seperti citra, teks, dan suara, tetapi umumnya membutuhkan data yang besar dan 
sumber daya komputasi yang lebih tinggi (misalnya GPU). 
b. Neuron, Layer, dan Fungsi Aktivasi 
Unit dasar ANN adalah neuron. Sebuah neuron menghitung jumlah berbobot dari seluruh 
masukannya ditambah bias, z = Σ (wi · xi) + b, kemudian meneruskan hasilnya melalui fungsi 
aktivasi, a = f(z). Bobot (weights) dan bias merupakan parameter yang dipelajari selama 
pelatihan. Neuron dikelompokkan dalam lapisan: input layer menerima data masukan, hidden 
layer memproses informasi, dan output layer menghasilkan prediksi. Fungsi aktivasi yang 
digunakan pada praktikum ini adalah sebagai berikut. 
Fungsi Aktivasi 
Rumus 
Penggunaan 
ReLU 
f(z) = max(0, z) 
Hidden layer; meneruskan nilai positif dan 
mengubah nilai negatif menjadi 0 sehingga 
jaringan dapat mempelajari pola non-
linear. 
Softmax 
softmax(zi) = exp(zi) / Σ 
exp(zj) 
Output layer klasifikasi multikelas; 
mengubah keluaran menjadi probabilitas 
setiap kelas yang berjumlah 1. Kelas 
dengan probabilitas terbesar menjadi 
prediksi. 
 
c. Multilayer Perceptron (MLP) 
Multilayer Perceptron (MLP) merupakan jenis ANN berjenis feedforward neural network, yaitu 
informasi diproses dari input layer menuju output layer tanpa umpan balik. Setiap neuron pada 
suatu lapisan terhubung ke seluruh neuron pada lapisan berikutnya (lapisan Dense atau fully 
connected layer). Jumlah parameter pada sebuah lapisan Dense adalah (jumlah input × jumlah 
neuron) + jumlah neuron (bias). Pada MLP, citra harus diubah (flatten) menjadi vektor satu 
dimensi (28 × 28 = 784 nilai) sehingga informasi tentang posisi dan ketetanggaan antarpiksel 
tidak diketahui secara langsung; hal ini menjadi keterbatasan MLP untuk data citra. 
d. Proses Pelatihan 
Pelatihan model dilakukan secara iteratif untuk memperkecil kesalahan prediksi. Algoritma 
backpropagation menghitung gradien loss terhadap setiap bobot, kemudian optimizer

<!-- page 3 -->
130 | H a l a m a n 
memperbarui bobot untuk menurunkan loss (gradient descent). Istilah penting pada proses 
pelatihan dirangkum sebagai berikut. 
Istilah 
Penjelasan 
Nilai pada Praktikum 
Loss 
Ukuran kesalahan prediksi. Sparse 
categorical crossentropy digunakan 
untuk klasifikasi multikelas dengan label 
berupa bilangan bulat (0 sampai 9); 
semakin kecil semakin baik. 
sparse_categorical_crossentropy 
Optimizer 
Algoritma pembaruan bobot. Adam 
adalah varian gradient descent dengan 
learning rate yang dinamis. 
adam 
Epoch 
Satu putaran penuh seluruh data latih 
digunakan untuk melatih model. 
3 
Batch size 
Jumlah data yang diproses sebelum 
bobot diperbarui. 
32 
Validation split Proporsi data latih yang dipisahkan 
sebagai data validasi untuk menilai 
kemampuan generalisasi model selama 
pelatihan (tidak digunakan untuk 
memperbarui bobot). 
0,2 (48.000 data latih dan 
12.000 data validasi) 
Iterasi per 
epoch 
Jumlah data latih dibagi batch size. 
48.000 / 32 = 1.500 
 
Data uji hanya digunakan pada akhir untuk mengukur kinerja model pada data yang benar-benar 
baru. Karena bobot awal dan urutan data pada setiap batch bersifat acak, hasil pelatihan dapat 
sedikit berbeda pada setiap eksekusi; untuk hasil yang dapat direproduksi dapat digunakan 
tf.keras.utils.set_random_seed(). 
e. Data Citra dan Praproses 
Citra grayscale direpresentasikan sebagai matriks piksel dengan nilai intensitas 0 sampai 255. 
Pada praktikum ini setiap citra berukuran 28 × 28 piksel. Nilai piksel dinormalisasi dengan 
membaginya dengan 255 sehingga berada pada rentang 0 sampai 1, yang membantu proses 
pelatihan menjadi lebih stabil dan cepat. Bentuk input berbeda pada kedua model: MLP menerima 
citra yang telah melalui proses flatten menjadi 784 nilai, sedangkan CNN menerima citra dengan 
struktur spasial dan channel, yaitu 28 × 28 × 1 (channel 1 untuk grayscale, 3 untuk citra berwarna 
RGB). 
f. Convolutional Neural Network (CNN) 
Convolutional Neural Network (CNN) adalah jenis ANN yang dirancang untuk memproses data 
berbentuk grid seperti citra dan banyak digunakan pada computer vision, misalnya klasifikasi 
citra, deteksi objek, dan pengenalan wajah. CNN terdiri atas beberapa lapisan utama berikut.

<!-- page 4 -->
131 | H a l a m a n 
Lapisan 
Fungsi 
Convolutional layer 
Filter (kernel) kecil, misalnya 3 × 3, digeser pada seluruh citra untuk 
menghasilkan feature map yang menandai keberadaan pola tertentu 
seperti garis, tepi, dan tekstur. Nilai filter dipelajari selama pelatihan. 
Pooling layer 
Memperkecil dimensi feature map dengan tetap mempertahankan 
informasi penting. Max pooling 2 × 2 mengambil nilai terbesar pada 
setiap jendela 2 × 2 sehingga dimensi menjadi setengahnya. 
Flatten layer 
Mengubah feature map multidimensi menjadi vektor satu dimensi. 
Fully connected layer 
Mengolah fitur hasil ekstraksi untuk menghasilkan prediksi kelas. 
Output layer 
Menghasilkan probabilitas setiap kelas menggunakan softmax. 
 
Ukuran output lapisan konvolusi tanpa padding dengan stride 1 adalah n − k + 1, sehingga citra 
28 × 28 yang diproses filter 3 × 3 menghasilkan feature map 26 × 26. Jumlah parameter lapisan 
konvolusi adalah (k × k × jumlah channel masukan + 1) × jumlah filter; untuk 32 filter 3 × 3 pada 
citra 1 channel diperoleh (3 × 3 × 1 + 1) × 32 = 320 parameter. Keunggulan CNN adalah filter 
yang sama digunakan pada seluruh area citra (parameter sharing) dan setiap filter hanya melihat 
area lokal (local connectivity), sehingga struktur spasial citra tetap dimanfaatkan dan fitur 
dipelajari secara otomatis tanpa ekstraksi fitur manual. 
g. Evaluasi Model Deep Learning 
Kinerja model dievaluasi menggunakan beberapa cara berikut. (1) Learning curve, yaitu grafik 
akurasi dan loss pada data latih dan data validasi untuk setiap epoch. Overfitting ditandai oleh 
akurasi latih yang terus naik sementara akurasi validasi mendatar atau turun dan loss validasi 
mulai naik. (2) Akurasi pada data uji menggunakan evaluate(). (3) Confusion matrix, dengan baris 
menunjukkan label aktual dan kolom menunjukkan label prediksi sehingga kesalahan antarkelas 
dapat diketahui. (4) Akurasi per kelas, yaitu jumlah prediksi benar pada suatu kelas dibagi jumlah 
data kelas tersebut (sama dengan recall per kelas), untuk mengetahui kelas yang mudah dan 
sulit dikenali. (5) Contoh prediksi benar dan salah untuk analisis kualitatif terhadap kesalahan 
model. Akurasi keseluruhan perlu dibaca bersama akurasi per kelas karena model dapat sangat 
baik pada sebagian kelas tetapi buruk pada kelas lain. 
h. Dataset 
Fashion-MNIST dikembangkan oleh Zalando Research sebagai alternatif dataset MNIST klasik 
untuk eksperimen klasifikasi citra. Dataset terdiri atas 70.000 citra grayscale berukuran 28 × 28 
piksel, yang terbagi menjadi 60.000 data latih dan 10.000 data uji, dengan 10 kategori produk 
fashion. 
Label 
Kategori 
Label 
Kategori 
0 
T-shirt/top 
5 
Sandal 
1 
Trouser 
6 
Shirt 
2 
Pullover 
7 
Sneaker

<!-- page 5 -->
132 | H a l a m a n 
Label 
Kategori 
Label 
Kategori 
3 
Dress 
8 
Bag 
4 
Coat 
9 
Ankle boot 
 
MNIST Handwritten Digits (digunakan pada Tugas Praktikum) berisi 70.000 citra grayscale 28 × 
28 piksel berupa angka tulisan tangan 0 sampai 9, terbagi menjadi 60.000 data latih dan 10.000 
data uji. Kedua dataset dapat dimuat langsung melalui tf.keras.datasets. 
i. Fungsi pada TensorFlow/Keras 
Fungsi 
Deskripsi 
tf.keras.datasets.fashion_mnist.load_data() 
Mengunduh dan memuat Fashion-MNIST 
dalam bentuk (x_train, y_train), (x_test, y_test); 
fungsi serupa tersedia pada mnist. 
tf.keras.Sequential([...]) 
Membangun model dengan lapisan yang 
disusun berurutan. 
layers.Input(), Flatten(), Dense() 
Lapisan input, lapisan pemerata citra menjadi 
vektor, dan lapisan fully connected. 
layers.Conv2D(), MaxPooling2D() 
Lapisan konvolusi dan max pooling pada CNN. 
model.compile(optimizer, loss, metrics) 
Menentukan optimizer, fungsi loss, dan metrik 
yang dipantau. 
model.fit(x, y, epochs, batch_size, 
validation_split) 
Melatih model dan mengembalikan objek 
history. 
model.evaluate(x, y) 
Menghitung loss dan akurasi pada data uji. 
model.predict(x) 
Menghasilkan probabilitas setiap kelas; 
np.argmax(axis=1) mengubahnya menjadi label 
prediksi. 
model.summary() 
Menampilkan ringkasan arsitektur dan jumlah 
parameter. 
history.history 
Dictionary berisi accuracy, loss, val_accuracy, 
dan val_loss setiap epoch. 
tf.math.confusion_matrix(y_true, y_pred) 
Membuat confusion matrix. 
9.5 Tahapan Praktikum 
Kasus: Pengenalan Produk Fashion 
Hands on ini membangun model klasifikasi yang mampu mengenali dan mengidentifikasi produk 
fashion berdasarkan gambar produk. Dua model klasifikasi yang dibangun adalah Multilayer 
Perceptron (MLP) dan Convolutional Neural Network (CNN) menggunakan framework 
TensorFlow untuk membangun, melatih, dan mengevaluasi model Artificial Neural Network 
(ANN). Dataset yang digunakan adalah Fashion-MNIST dengan 10 kategori (lihat tabel label pada 
Dasar Teori).

<!-- page 6 -->
133 | H a l a m a n 
A. Persiapan dan Memuat Data 
Import library, muat Fashion-MNIST, lalu normalisasi nilai piksel menjadi rentang 0 sampai 1. Saat 
pertama kali dijalankan, dataset akan diunduh otomatis dari Keras dataset. 
 
Contoh hasil: 
Ukuran data latih: (60000, 28, 28) 
Ukuran data uji: (10000, 28, 28) 
Data latih terdiri atas 60.000 citra dan data uji 10.000 citra, masing-masing berukuran 28 × 28 
piksel. 
 
B. Mengenali Data 
1. Sampel Citra untuk Setiap Kategori 
Tampilkan satu contoh citra untuk setiap kategori produk fashion beserta labelnya.

<!-- page 7 -->
134 | H a l a m a n 
 
Gambar 9.1 Sampel Citra Fashion-MNIST untuk Setiap Kategori 
2. Citra sebagai Matriks Piksel 
Tampilkan citra pertama pada data latih beserta matriks pikselnya. Citra grayscale berukuran 28 
× 28 sehingga direpresentasikan sebagai matriks 28 baris dan 28 kolom. 
 
 
Gambar 9.2 Citra Pertama pada Data Latih (Ankle Boot)

<!-- page 8 -->
135 | H a l a m a n 
Contoh hasil matriks piksel gambar. 
 
Nilai piksel telah dinormalisasi sehingga berada pada rentang 0 sampai 1 (0 menunjukkan piksel 
kosong dan mendekati 1 menunjukkan piksel dengan intensitas tinggi). Model deep learning akan 
mempelajari pola dari matriks angka seperti ini. 
 
C. Multilayer Perceptron (MLP) 
1. Arsitektur dan Pelatihan Model 
MLP yang dibangun terdiri atas lapisan input di-flatten menjadi 784 nilai, dua hidden layer, dan 
output layer dengan 10 neuron (satu neuron untuk setiap kelas) menggunakan softmax. 
Arsitektur model adalah sebagai berikut. 
Layer 
Jumlah Neuron 
Fungsi Aktivasi 
Input (Flatten) 
784 
- 
Hidden Layer 1 
128 
ReLU 
Hidden Layer 2 
64 
ReLU 
Output Layer 
10 
Softmax 
 
Bangun model, tentukan cara pelatihan menggunakan compile(), latih model dengan 3 epoch, 
kemudian evaluasi pada data uji. Pada kode ini lapisan input didefinisikan dengan 
tf.keras.layers.Input() agar tidak muncul peringatan penggunaan input_shape pada lapisan 
Flatten.

<!-- page 9 -->
136 | H a l a m a n 
 
Contoh hasil (nilai dapat sedikit berbeda pada setiap eksekusi): 
Epoch 1/3 
1500/1500 ━━━━━━━━━━━━━━━━━━━━ 6s 3ms/step - accuracy: 0.8214 - loss: 0.5069 - 
val_accuracy: 0.8536 - val_loss: 0.4022 
Epoch 2/3 
1500/1500 ━━━━━━━━━━━━━━━━━━━━ 6s 4ms/step - accuracy: 0.8629 - loss: 0.3761 - 
val_accuracy: 0.8525 - val_loss: 0.3944 
Epoch 3/3 
1500/1500 ━━━━━━━━━━━━━━━━━━━━ 5s 3ms/step - accuracy: 0.8752 - loss: 0.3403 - 
val_accuracy: 0.8684 - val_loss: 0.3535 
313/313 ━━━━━━━━━━━━━━━━━━━━ 1s 1ms/step - accuracy: 0.8636 - loss: 0.3787 
Test Accuracy: 0.8636000156402588 
 
Setiap epoch terdiri atas 1.500 iterasi (48.000 data latih dibagi batch size 32), sedangkan 12.000 
data lainnya digunakan sebagai data validasi. Akurasi pada data uji adalah 0,8636.

<!-- page 10 -->
137 | H a l a m a n 
2. Ringkasan Struktur Arsitektur 
Tampilkan ringkasan arsitektur dan jumlah parameter model. 
 
Contoh hasil: 
 
Jumlah parameter yang dilatih (trainable params) adalah 109.386 (100.480 + 8.256 + 650), sama 
dengan hasil perhitungan manual: 784 × 128 + 128 = 100.480; 128 × 64 + 64 = 8.256; dan 64 × 
10 + 10 = 650. Baris Total params pada summary() (328.160) juga mencakup parameter 
optimizer Adam (218.774) sehingga lebih besar daripada jumlah parameter yang dilatih. 
3. Evaluasi: Riwayat Pelatihan dan Learning Curve 
Tampilkan riwayat akurasi dan loss pada setiap epoch dalam bentuk DataFrame, kemudian 
gambarkan learning curve akurasi data latih dan data validasi. 
 
Contoh hasil:

<!-- page 11 -->
138 | H a l a m a n 
 
Gambar 9.3 Learning Curve Akurasi Model MLP (3 Epoch) 
Akurasi latih meningkat dari 0,821 menjadi 0,875, akurasi validasi meningkat dari 0,854 menjadi 
0,868, dan loss validasi terus turun (0,402 menjadi 0,354). Hal ini menunjukkan model masih 
belajar dan belum terlihat gejala overfitting pada 3 epoch. 
4. Prediksi, Confusion Matrix, dan Akurasi per Kelas 
Lakukan prediksi pada data uji. Keluaran predict() berupa probabilitas untuk 10 kelas sehingga 
kelas prediksi ditentukan menggunakan np.argmax(). Selanjutnya hitung confusion matrix dan 
akurasi untuk setiap kelas.

<!-- page 12 -->
139 | H a l a m a n 
Contoh hasil: 
 
 
Kelas yang paling mudah dikenali adalah kelas 8 (Bag) dan 9 (Ankle boot) dengan akurasi 97,7%, 
sedangkan kelas yang paling sulit adalah kelas 6 (Shirt) dengan akurasi 57,3%. Pada baris kelas 
6 terlihat bahwa Shirt paling sering salah dikenali sebagai T-shirt/top (185 citra), Pullover (113 
citra), dan Coat (91 citra), yaitu kategori pakaian atasan yang bentuknya mirip. 
5. Contoh Prediksi Benar dan Salah 
Tampilkan 10 contoh citra data uji yang diprediksi benar dan 10 contoh yang diprediksi salah 
beserta kelas aktual dan kelas prediksinya.

<!-- page 13 -->
140 | H a l a m a n 
 
Gambar 9.4 Contoh Prediksi Benar Model MLP 
 
Gambar 9.5 Contoh Prediksi Salah Model MLP 
Amati citra yang salah diprediksi: apakah bentuknya memang mirip dengan kelas yang diprediksi? 
Analisis kualitatif ini membantu memahami keterbatasan model, misalnya pada kategori pakaian 
atas yang bentuknya serupa. 
D. Convolutional Neural Network (CNN) 
1. Arsitektur dan Pelatihan Model 
CNN yang dibangun terdiri atas satu lapisan konvolusi, satu lapisan max pooling, flatten, satu fully 
connected layer, dan output layer. Arsitektur model adalah sebagai berikut. 
Layer 
Konfigurasi 
Fungsi Aktivasi 
Input 
28 × 28 × 1 
- 
Convolutional 
32 filter, kernel 3 × 3 
ReLU 
Max Pooling 
Pool size 2 × 2 
- 
Flatten 
Vektor 1 dimensi 
-

<!-- page 14 -->
141 | H a l a m a n 
Layer 
Konfigurasi 
Fungsi Aktivasi 
Fully Connected 
64 neuron 
ReLU 
Output 
10 neuron 
Softmax 
 
CNN membutuhkan input dengan dimensi channel sehingga data citra perlu diubah bentuknya 
dari (28, 28) menjadi (28, 28, 1) menggunakan reshape().

<!-- page 15 -->
142 | H a l a m a n 
Contoh hasil (nilai dapat sedikit berbeda pada setiap eksekusi): 
Epoch 1/3 
1500/1500 ━━━━━━━━━━━━━━━━━━━━ 19s 12ms/step - accuracy: 0.8473 - loss: 0.4350 - 
val_accuracy: 0.8902 - val_loss: 0.3164 
Epoch 2/3 
1500/1500 ━━━━━━━━━━━━━━━━━━━━ 20s 14ms/step - accuracy: 0.8956 - loss: 0.2898 - 
val_accuracy: 0.8988 - val_loss: 0.2826 
Epoch 3/3 
1500/1500 ━━━━━━━━━━━━━━━━━━━━ 19s 12ms/step - accuracy: 0.9107 - loss: 0.2469 - 
val_accuracy: 0.8888 - val_loss: 0.3037 
313/313 ━━━━━━━━━━━━━━━━━━━━ 2s 4ms/step - accuracy: 0.8840 - loss: 0.3128 
CNN Test Accuracy: 0.8840000033378601 
2. Ringkasan Struktur Arsitektur 
 
Contoh hasil: 
 
 
Konvolusi 3 × 3 mengubah ukuran citra dari 28 × 28 menjadi 26 × 26 dengan 32 feature map 
(320 parameter), max pooling memperkecilnya menjadi 13 × 13 × 32, dan flatten menghasilkan 
vektor 5.408 nilai. Jumlah parameter yang dilatih adalah 347.146, hampir tiga kali lipat MLP 
(109.386), dan sebagian besar berada pada lapisan Dense setelah flatten (346.176). 
Konvolusinya sendiri hanya memerlukan 320 parameter.

<!-- page 16 -->
143 | H a l a m a n 
3. Evaluasi: Riwayat Pelatihan dan Learning Curve 
 
Contoh hasil: 
 
 
Gambar 9.6 Learning Curve Akurasi Model CNN (3 Epoch) 
Akurasi latih CNN terus meningkat hingga 0,911, tetapi akurasi validasi tertinggi dicapai pada 
epoch ke-2 (0,899) kemudian turun menjadi 0,889 pada epoch ke-3, dan loss validasi naik dari 
0,283 menjadi 0,304. Ini merupakan tanda awal overfitting: model semakin menyesuaikan diri 
dengan data latih, tetapi kemampuan generalisasinya tidak lagi membaik.

<!-- page 17 -->
144 | H a l a m a n 
4. Akurasi per Kelas 
Hitung akurasi setiap kelas pada data uji dan visualisasikan dalam diagram batang. 
 
Contoh hasil: 
Persentasi prediksi benar per kelas : 
0: 68.50%   1: 98.10%   2: 79.00%   3: 88.10%   4: 77.00% 
5: 98.70%   6: 86.80%   7: 94.30%   8: 97.40%   9: 96.10%

<!-- page 18 -->
145 | H a l a m a n 
 
Gambar 9.7 Akurasi per Kelas Model CNN (3 Epoch) 
5. Confusion Matrix 
 
Contoh hasil: 
 
 
Pada CNN, kelas yang paling sulit dikenali adalah kelas 0 (T-shirt/top) dengan akurasi 68,5%; 
sebanyak 279 citra T-shirt/top salah diprediksi sebagai Shirt (kelas 6). Kelas yang paling mudah 
dikenali adalah kelas 5 (Sandal) dengan akurasi 98,7%.

<!-- page 19 -->
146 | H a l a m a n 
E. Perbandingan MLP dan CNN (3 Epoch) 
Tabel berikut merangkum perbandingan kedua model setelah pelatihan 3 epoch berdasarkan 
hasil pada langkah sebelumnya. 
Aspek 
MLP 
CNN 
Jumlah parameter yang dilatih 
109.386 
347.146 
Akurasi latih (epoch ke-3) 
0,8752 
0,9107 
Akurasi validasi (epoch ke-3) 
0,8684 
0,8888 
Akurasi uji 
0,8636 
0,8840 
Kelas dengan akurasi tertinggi 
8 (Bag) dan 9 (Ankle boot): 
97,7% 
5 (Sandal): 98,7% 
Kelas dengan akurasi terendah 
6 (Shirt): 57,3% 
0 (T-shirt/top): 68,5% 
 
CNN memberikan akurasi uji yang lebih tinggi (0,884 dibandingkan 0,864) karena memanfaatkan 
struktur spasial citra, tetapi akurasi keseluruhan belum dapat dijadikan acuan untuk seluruh 
kondisi: kelas 0 justru menurun dari 86,5% (MLP) menjadi 68,5% (CNN), sedangkan kelas 6 
meningkat dari 57,3% menjadi 86,8%. Oleh karena itu analisis akurasi per kelas dan confusion 
matrix tetap diperlukan. Karena hasil pelatihan dipengaruhi inisialisasi acak, selisih yang kecil 
sebaiknya tidak dianggap sebagai perbedaan yang sudah pasti. 
9.6 Praktik Mandiri 
Pada praktik mandiri ini anda akan menganalisis pengaruh jumlah epoch terhadap kinerja model 
MLP dan CNN pada dataset Fashion-MNIST. Bangun ulang kedua model dari awal (jalankan 
kembali sel yang membuat model) sebelum melatih dengan jumlah epoch yang baru; apabila fit() 
dijalankan lagi pada model yang sama, pelatihan akan dilanjutkan dari bobot sebelumnya 
sehingga perbandingan menjadi tidak adil. 
1. Ganti jumlah epoch model MLP dan CNN menjadi 8 (parameter lain tidak diubah), kemudian 
jalankan seluruh tahap pelatihan dan evaluasi (riwayat pelatihan, learning curve, akurasi uji, 
akurasi per kelas, dan confusion matrix). 
2. Bandingkan hasil evaluasi MLP dengan 3 epoch dan 8 epoch. Jelaskan hasil perbandingan 
performa model yang anda amati. 
3. Bandingkan hasil evaluasi CNN dengan 3 epoch dan 8 epoch. Jelaskan hasil perbandingan 
performa model yang anda amati. 
4. Bandingkan hasil evaluasi model MLP dan CNN dengan 8 epoch. Jelaskan hasil 
perbandingan performa model yang Anda amati.

<!-- page 20 -->
147 | H a l a m a n 
Gunakan tabel berikut untuk merangkum hasil sebagai dasar analisis. Perhatikan pula selisih 
akurasi latih dan akurasi validasi, tren loss validasi, serta kelas yang paling mudah dan paling sulit 
dikenali. 
Model 
Akurasi 
Latih 
Akurasi 
Validasi 
Akurasi Uji 
Kelas 
Tertinggi 
Kelas 
Terendah 
MLP 3 epoch 
 
 
 
 
 
MLP 8 epoch 
 
 
 
 
 
CNN 3 epoch 
 
 
 
 
 
CNN 8 epoch 
 
 
 
 
 
9.7 Tugas Praktikum 
Tugas akan diberikan saat pelaksanaan praktikum.
