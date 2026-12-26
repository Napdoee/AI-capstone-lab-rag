---
source: moodle-prac.labsi.web.id/course-112/praktik-mandiri-5-assignment-Modul_205_20DM.pdf
type: modul
course_id: 112
title: praktik-mandiri-5-assignment-Modul_205_20DM
pages: 14
---

# praktik-mandiri-5-assignment-Modul_205_20DM

<!-- page 1 -->
53 | H a l a m a n 
MODUL 5 
REGRESI 
 
5.1 Deskripsi Praktikum 
Praktikum ini membahas regresi, salah satu teknik dasar pemodelan data mining yang digunakan 
untuk mempelajari hubungan antara beberapa variabel sehingga dapat menjawab pertanyaan 
atau membuat prediksi nilai numerik. Mahasiswa akan berlatih membangun model regresi linear 
sederhana dan regresi linear berganda menggunakan Scikit-learn, mulai dari menentukan fitur 
dan target, membagi data menjadi data latih dan data uji (train-test split), melatih model, 
melakukan prediksi, hingga mengevaluasi model menggunakan MAE, RMSE, dan R². Praktikum 
menggunakan kasus prediksi IPK akhir mahasiswa berdasarkan IP semester awal. Luaran 
praktikum berupa model regresi, hasil evaluasi, serta interpretasi hasil evaluassi 
5.2 Syarat Kompetensi 
1. Pemahaman bahwa dataset yang akan dimodelkan harus telah melalui tahap preprocessing 
(bebas dari missing value, duplikat, dan outlier yang tidak valid). 
2. Pemahaman dasar pengolahan data menggunakan Python (pandas), termasuk membaca 
dataset, memilih kolom, dan menampilkan data pada DataFrame. 
3. Pemahaman konsep fitur dan target/label pada suatu dataset serta jenis data numerik dan 
kategorikal. 
4. Pemahaman dasar visualisasi data, khususnya scatter plot, serta cara membaca hubungan 
dan korelasi antara dua variabel numerik. 
5. Pemahaman dasar persamaan garis lurus (y = a + bx), termasuk makna intercept dan 
gradien. 
6. Pemahaman dasar operasi statistik yang digunakan pada evaluasi model, yaitu selisih 
(error), nilai mutlak, kuadrat, akar kuadrat, dan rata-rata. 
5.3 Tujuan Praktikum 
1. Mahasiswa mampu menjelaskan konsep regresi serta perbedaan regresi linear sederhana 
dan regresi linear berganda. 
2. Mahasiswa mampu menentukan fitur dan target pada kasus regresi. 
3. Mahasiswa mampu membagi dataset menjadi data latih dan data uji menggunakan 
train_test_split. 
4. Mahasiswa mampu membangun model regresi linear menggunakan Scikit-learn serta 
membaca intercept, koefisien, dan persamaan regresi. 
5. Mahasiswa mampu melakukan prediksi pada data uji maupun data baru. 
6. Mahasiswa mampu mengevaluasi dan membandingkan model regresi menggunakan MAE, 
RMSE, dan R².

<!-- page 2 -->
54 | H a l a m a n 
5.4 Dasar Teori 
a. Regresi 
Regresi adalah teknik pemodelan pada supervised learning yang digunakan untuk mempelajari 
hubungan antara satu atau lebih variabel independen (fitur) dengan variabel dependen (target) 
yang bernilai numerik kontinu. Model yang telah dipelajari dapat digunakan untuk memprediksi 
nilai target pada data baru. Contohnya adalah memprediksi IPK akhir mahasiswa berdasarkan IP 
semester awal atau memprediksi harga rumah berdasarkan luas tanah dan jumlah kamar. 
Berbeda dengan klasifikasi yang memprediksi kategori, regresi memprediksi nilai berupa angka. 
b. Regresi Linear Sederhana 
Regresi linear sederhana menggunakan satu fitur (x) untuk memprediksi target (y) dengan 
persamaan garis lurus berikut. 
ŷ = b0 + b1 · x 
Nilai b0 disebut intercept, yaitu nilai prediksi ketika x bernilai 0, sedangkan b1 disebut koefisien 
(slope), yaitu perubahan rata-rata nilai prediksi untuk setiap kenaikan satu satuan x. Sebagai 
ilustrasi, persamaan harga_rumah = 100 + 20 × luas berarti setiap penambahan luas sebesar 
satu satuan maka prediksi harga rumah meningkatkan sebesar 20 satuan. Nilai b0 dan b1 
diperoleh dari data latih menggunakan metode kuadrat terkecil (least squares), yaitu memilih 
garis yang meminimalkan jumlah kuadrat selisih antara nilai aktual dan nilai prediksi. 
c. Regresi Linear Berganda 
Regresi linear berganda menggunakan dua fitur atau lebih untuk memprediksi satu target dengan 
persamaan berikut. 
ŷ = b0 + b1 · x1 + b2 · x2 + ... + bk · xk 
Setiap koefisien menunjukkan perubahan rata-rata prediksi akibat kenaikan satu satuan fitur 
terkait dengan anggapan fitur lain tetap. Interpretasi koefisien perlu dilakukan dengan hati-hati. 
Apabila antarfitur saling berkorelasi sangat tinggi (multikolinearitas), tanda dan besar koefisien 
dapat menjadi sulit ditafsirkan. Koefisien antarfitur juga tidak dapat dibandingkan secara langsung 
apabila skala fitur berbeda. 
d. Pembagian Data Latih dan Data Uji 
Model perlu diuji pada data yang tidak digunakan saat pelatihan agar kemampuan prediksinya 
pada data baru dapat diukur dengan tepat. Oleh karena itu, dataset dibagi menjadi data latih 
(train) untuk melatih model dan data uji (test) untuk mengevaluasi model. Pembagian yang umum 
digunakan adalah 80% data latih dan 20% data uji. Fungsi train_test_split() dari Scikit-learn 
melakukan pembagian secara acak, dengan parameter test_size untuk menentukan proporsi 
data uji dan random_state untuk menetapkan nilai acak tetap sehingga hasil pembagian dapat 
direproduksi. Pembagian data juga merupakan langkah penting untuk mencegah data leakage.

<!-- page 3 -->
55 | H a l a m a n 
e. Prediksi 
Setelah model dilatih, nilai target dapat diprediksi menggunakan fungsi predict(). Data yang 
diberikan harus memiliki fitur yang sama dengan data latih, baik jumlah, urutan, maupun nama 
kolomnya. Prediksi dapat dilakukan pada data uji untuk keperluan evaluasi, maupun pada data 
baru yang nilai targetnya belum diketahui. 
f. Evaluasi Model Regresi 
Evaluasi dilakukan dengan membandingkan nilai aktual (y) dengan nilai prediksi (ŷ) pada data uji. 
Tiga metrik yang umum digunakan adalah sebagai berikut. 
Metrik 
Rumus 
Interpretasi 
MAE (Mean 
Absolute Error) 
MAE = (1/n) Σ |y − ŷ| 
Rata-rata selisih mutlak antara nilai aktual 
dan prediksi. Satuannya sama dengan 
target; semakin kecil nilai metrik, maka 
semakin baik model yang dihasilkan. 
RMSE (Root Mean 
Squared Error) 
RMSE = √[(1/n) Σ (y − ŷ)²] Akar dari rata-rata kuadrat selisih. 
Satuannya sama dengan target dan lebih 
sensitif terhadap kesalahan besar; 
Semakin kecil nilai metrik, maka semakin 
baik model yang dihasilkan. 
R² (Koefisien 
Determinasi) 
R² = 1 − Σ(y − ŷ)² / Σ(y − 
ȳ)² 
Proporsi variasi target yang dapat 
dijelaskan model. Semakin mendekati 1 
menunjukkan model semakin baik; 
 
MAE dan RMSE harus dibaca sesuai skala target. Nilai 0,03 pada target IPK (skala 0–4) memiliki 
makna yang berbeda dengan nilai 0,03 pada target harga rumah dalam jutaan rupiah. Selain itu, 
apabila jumlah data uji sangat sedikit, nilai metrik menjadi tidak stabil dan belum dapat 
digeneralisasi. 
Koefisien determinasi menunjukkan sejauh mana kontribusi fitur dalam model regresi mampu 
menjelaskan variasi dari atribut targetnya. Sebagai contoh, apabila nilai R2 = 0.80 berarti 80% 
variasi pada variabel dependen (target) dapat dijelaskan oleh variabel independent (fitur) dalam 
model, sedangkan 20% sisanya dijelaskan oleh faktor lain yang tidak termasuk dalam model atau 
oleh variasi acak. 
g. Alur Pemodelan Regresi 
1. Tentukan fitur (X) dan target (y). 
2. Visualisasikan hubungan antara fitur dan target (misalnya dengan scatter plot). 
3. Bagi data menjadi data latih dan data uji. 
4. Buat dan latih model menggunakan data latih (fit). 
5. Lakukan prediksi pada data uji (predict). 
6. Evaluasi hasil prediksi model menggunakan MAE, RMSE, dan R². 
7. Interpretasi hasil evaluasi model.

<!-- page 4 -->
56 | H a l a m a n 
 
h. Fungsi pada Scikit-learn  
Berikut fungsi Scikit-learn yang  digunakan untuk proses pemodelan dengan teknik regresi. 
Fungsi/Atribut 
Deskripsi 
train_test_split() 
Membagi fitur dan target menjadi data latih dan 
data uji. 
LinearRegression() 
Membuat model regresi linear. 
model.fit(X_train, y_train) 
Melatih model menggunakan data latih. 
model.predict(X) 
Memprediksi nilai target berdasarkan fitur X. 
model.intercept_ 
Nilai intercept (b0) hasil pelatihan model. 
model.coef_ 
Nilai koefisien (b1, b2, ...) hasil pelatihan model. 
r2_score(y_true, y_pred) 
Menghitung nilai R². 
mean_absolute_error(y_true, y_pred) 
Menghitung nilai MAE. 
mean_squared_error(y_true, y_pred) 
Menghitung nilai MSE; RMSE diperoleh dengan 
np.sqrt() pada nilai MSE. 
5.5 Tahapan Praktikum 
Praktikum ini menggunakan dua dataset sederhana data alumni, yaitu dataset_alumni_1.csv 
(atribut IPS1 dan IPK_Akhir) untuk regresi linear sederhana serta dataset_alumni_2.csv (atribut 
IPS1, IPS2, IPS3, dan IPK_Akhir) untuk regresi linear berganda. Kasus yang diselesaikan adalah 
memprediksi IPK akhir mahasiswa berdasarkan IP semester awal. Masing-masing dataset terdiri 
atas 10 data. 
A. Persiapan dan Import Library 
Import seluruh library yang dibutuhkan pada praktikum ini.

<!-- page 5 -->
57 | H a l a m a n 
B. Regresi Linear Sederhana 
1. Memuat Dataset 
Baca dataset dan tampilkan seluruh datanya. Hasil kode berupa tabel 10 baris dengan dua 
atribut, yaitu IPS1 dan IPK_Akhir. 
Contoh isi dataset: 
 
2. Menentukan Fitur dan Target 
Pilih IPS1 sebagai fitur (X) dan IPK_Akhir sebagai target (y). Perhatikan bahwa fitur ditulis dengan 
dua pasang kurung siku ([[...]]) agar hasilnya berupa DataFrame dua dimensi sebagaimana 
disyaratkan Scikit-learn, sedangkan target berupa Series. 
 
3. Visualisasi Sebelum Pemodelan (Scatter Plot) 
Sebelum membangun model, amati hubungan antara IP semester 1 dan IPK lulus menggunakan 
scatter plot. Pola titik yang cenderung membentuk garis lurus menunjukkan bahwa regresi linear 
layak digunakan.

<!-- page 6 -->
58 | H a l a m a n 
 
 
 
Gambar 5.1 Scatter Plot IP Semester 1 Vs IPK Lulus 
4. Membagi Data Latih dan Data Uji 
Bagi dataset dengan proporsi 80% data latih dan 20% data uji. Hasil kode menunjukkan 8 data 
sebagai data latih dan 2 data sebagai data uji.

<!-- page 7 -->
59 | H a l a m a n 
5. Membangun dan Melatih Model 
Buat model LinearRegression, latih menggunakan data latih, lalu tampilkan intercept, koefisien, 
dan persamaan regresinya. 
 
 
Contoh hasil: 
 
 
Persamaan tersebut berarti setiap kenaikan 1 poin IP semester 1 diikuti kenaikan prediksi IPK 
akhir sebesar sekitar 0,82 poin. 
6. Prediksi 
a. Lakukan prediksi IPK pada data uji. 
 
Contoh hasil: 
 
Hasil prediksi menunjukkan model memprediksi IPK untuk data uji 1 sebesar 3.57 dan data uji 
dua bernilai 2.76.

<!-- page 8 -->
60 | H a l a m a n 
b. Lakukan prediksi IPK untuk mahasiswa baru dengan IPS1 = 3,97. Data baru dibuat dalam 
bentuk DataFrame dengan nama kolom yang sama dengan data latih, dan hasilnya disimpan 
pada variabel terpisah agar tidak menimpa hasil prediksi data uji. 
 
Contoh hasil: 
 
Hasil prediksi IPK mahasiswa dengan IPS1 sebesar 3.97 adalah 3.88 
c. Membuat tabel perbandingan IPK aktual dan IPK prediksi pada data uji.  
 
Hasil kode berupa tabel yang dapat digunakan untuk melihat langsung perbedaan nilai IPK 
sebenarnya (IPK_aktual) dan IPK hasil prediksi model (IPK_prediksi) 
7. Evaluasi Model 
Hitung R², MAE, dan RMSE menggunakan data uji berupa nilai IPK sebenarnya (y_test) dan hasil 
prediksinya (y_pred_sed).

<!-- page 9 -->
61 | H a l a m a n 
Contoh hasil (dibulatkan tiga angka di belakang koma): 
 
 
 
 
 
Nilai MAE sebesar 0,027 berarti rata-rata selisih prediksi dengan IPK aktual hanya sekitar 0,027 
poin, dan nilai R² yang mendekati 1 menunjukkan model menjelaskan hampir seluruh variasi IPK 
ada data uji. Perlu diingat bahwa data uji hanya terdiri atas 2 data sehingga hasil ini belum dapat 
digeneralisasi.  
 
8. Visualisasi Garis Regresi 
Tampilkan garis regresi hasil pelatihan beserta data latih. 
 
 
Gambar 5.2 Garis Regresi pada Data Latih 
C. Regresi Linear Berganda 
1. Memuat Dataset, Menentukan Fitur dan Target, serta Membagi Data 
Dataset kedua memiliki tiga fitur, yaitu IPS1, IPS2, dan IPS3, dengan target IPK_Akhir. Pembagian 
data latih dan data uji menggunakan proporsi dan nilai random_state yang sama seperti pada 
regresi linear sederhana agar kedua model dapat dibandingkan secara adil.

<!-- page 10 -->
62 | H a l a m a n 
 
Contoh isi dataset: 
 
2. Pemodelan dan Prediksi 
Latih model regresi linear berganda menggunakan seluruh fitur, kemudian lakukan prediksi IPK 
pada data uji. 
Contoh hasil prediksi:

<!-- page 11 -->
63 | H a l a m a n 
3. Hasil Pemodelan: Intercept, Koefisien, dan Persamaan Regresi 
 
Contoh hasil: 
 
Catatan: koefisien IPS1 dan IPS2 bernilai negatif walaupun ketiga IP semester berkorelasi sangat 
tinggi dan positif terhadap IPK akhir. Hal ini tidak berarti IPS1 atau IPS2 menurunkan IPK, 
melainkan akibat multikolinearitas (nilai korelasi antarfitur pada dataset ini sekitar 0,996 sampai 
0,998) dan jumlah data latih yang sangat sedikit. Karena itu, koefisien pada regresi berganda 
tidak dapat ditafsirkan satu per satu secara sembarangan. 
4. Hasil Prediksi Data Uji 
Membuat tabel perbandingan IPK aktual dan IPK prediksi pada data uji.

<!-- page 12 -->
64 | H a l a m a n 
5. Evaluasi Model 
Hitung R², MAE, dan RMSE menggunakan data uji berupa nilai IPK sebenarnya (y_test) dan hasil 
prediksinya (y_pred_sed). 
 
Contoh hasil: 
 
D. Perbandingan Hasil Evaluasi Model 
Membandingkan hasil evaluasi kedua model pada data uji yang sama. 
Model 
R² 
MAE 
RMSE 
Regresi Linear Sederhana 
0,996 
0,027 
0,027 
Regresi Linear Berganda 
0,996 
0,022 
0,026 
 
5.6 Praktik Mandiri 
Pada praktik mandiri ini, anda akan membangun model regresi linear berganda untuk 
memprediksi harga jual rumah menggunakan data perumahan (housing data) dari koleksi 
Rdatasets (https://vincentarelbundock.github.io/Rdatasets/). Data berisi harga jual rumah di kota 
Windsor beserta karakteristik fisik dan fasilitas rumah. Variabel price digunakan sebagai variabel 
dependen (target), sedangkan variabel lainnya digunakan sebagai variabel independen (fitur). 
Variabel 
Deskripsi 
price 
Harga jual rumah (juta rupiah) 
lotsize 
Luas tanah dalam satuan meter persegi 
bedrooms 
Jumlah kamar tidur 
bathrms 
Jumlah kamar mandi lengkap

<!-- page 13 -->
65 | H a l a m a n 
Variabel 
Deskripsi 
stories 
Jumlah lantai rumah, tidak termasuk basement 
driveway 
Menunjukkan apakah rumah memiliki jalan masuk (driveway) 
recroom 
Menunjukkan apakah rumah memiliki ruang rekreasi (recreational room) 
fullbase 
Menunjukkan apakah rumah memiliki basement yang selesai dibangun 
(full finished basement) 
gashw 
Menunjukkan apakah rumah menggunakan gas untuk memanaskan air 
airco 
Menunjukkan apakah rumah memiliki sistem pendingin udara sentral 
(central air conditioning) 
garagepl 
Jumlah tempat parkir di garasi 
prefarea 
Menunjukkan apakah rumah berada di kawasan yang dianggap sebagai 
lingkungan pilihan (preferred neighbourhood) di kota tersebut 
 
Muat dataset Housing_cleaned.csv, lalu lengkapi bagian yang masih kosong (____) pada kode 
berikut. 
# Load dan Membaca Data 
df_rumah = pd.read_csv('dataset/Housing_cleaned.csv') 
  
display(df_rumah.head()) 
  
df_rumah.drop(df_rumah.columns[df_rumah.columns.str.contains('unnamed', 
case=False)], axis=1, inplace=True) 
  
print(df_rumah.info()) 
print(df_rumah.columns) 
 
# Penentuan fitur dan Target 
X_rumah = df_rumah[[____]] 
y_rumah = df_rumah[____] 
  
# Membagi data latih dan data uji 
X_train, X_test, y_train, y_test = train_test_split(____, ____, test_size=0.2, 
random_state=42) 
  
# Pemodelan 
model_lr_rumah = ____ # membuat model 
model_lr_rumah.fit(____, ____) # melatih model 
  
y_pred_rumah = model_lr_rumah.____(____) # prediksi harga dengan data uji 
  
# Hasil Pemodelan 
# Cetak Persamaan regresi 
print("Persamaan Regresi:") 
print(f"price = {model_lr_rumah.intercept_:.2f}", end="") 
  
for fitur, coef in zip(X_rumah.columns, model_lr_rumah.coef_): 
    print(f" + {coef:.2f}*{fitur}", end="")

<!-- page 14 -->
66 | H a l a m a n 
# Hasil Prediksi 
harga_aktual_pred = pd.DataFrame({ 
    'price_aktual': ____, 
    'price_prediksi': ____.round(2) 
    }) 
  
df_hasil = pd.concat([X_test, harga_aktual_pred], axis=1) 
display(df_hasil) 
  
# Evaluasi Model 
r2_model_rumah = ____(____, ____) 
mae_model_rumah = ____(____, ____) 
rmse_model_rumah = np.sqrt(____(____, ____)) 
  
print("Hasil Evaluasi Model Prediksi Harga Rumah") 
print("R2 Score:", ____) 
print("MAE:", ____) 
print("RMSE:", ____) 
 
Setelah kode dilengkapi dan dijalankan, jawab pertanyaan berikut. 
1. Tampilkan struktur dataset (info()) dan pastikan kolom Unnamed telah dihapus. Tuliskan 
jumlah baris dan kolom dataset. 
2. Gunakan seluruh variabel selain price sebagai fitur, lalu tampilkan persamaan regresi yang 
dihasilkan. Jelaskan maksud dari nilai koefisien tiga fitur pertama pada persamaan tersebut. 
3. Tampilkan tabel perbandingan price_aktual dan price_prediksi pada data uji, kemudian hitung 
R², MAE, dan RMSE. Interpretasikan nilai MAE dalam satuan juta rupiah.  
4. Menurut Anda, apakah nilai R² yang diperoleh sudah cukup baik? Jelaskan alasan Anda. 
5. Buatlah satu data rumah baru (satu baris DataFrame dengan seluruh fitur) berdasarkan 
spesifikasi pilihan Anda, lalu prediksi harganya menggunakan model yang telah dilatih. 
5.7 Tugas Praktikum 
Tugas akan diberikan saat pelaksanaan praktikum.
