---
source: moodle-prac.labsi.web.id/course-112/modul-4-file-Modul_204_20DM.pdf
type: modul
course_id: 112
title: modul-4-file-Modul_204_20DM
pages: 19
---

# modul-4-file-Modul_204_20DM

<!-- page 1 -->
34 | H a l a m a n 
MODUL 4 
EXPLORATORY DATA ANALYSIS (EDA) 
 
4.1 Deskripsi Praktikum 
Praktikum ini membahas Exploratory Data Analysis (EDA), yaitu proses memahami karakteristik 
dan pola yang terdapat dalam data menggunakan statistik deskriptif dan visualisasi data. 
Mahasiswa akan berlatih melakukan analisis univariat, bivariat, dan multivariat, serta menghitung 
dan membaca korelasi antaratribut menggunakan matriks korelasi dan heatmap. Library utama 
yang digunakan adalah pandas, matplotlib, dan seaborn. Praktikum menggunakan dataset 
sintetis alumni Program Studi Sistem Informasi yang telah melalui tahap preprocessing, dengan 
kasus ketepatan waktu kelulusan mahasiswa. Luaran praktikum berupa visualisasi data, 
informasi, dan insight yang menjawab pertanyaan analisis. 
4.2 Syarat Kompetensi 
1. Pemahaman dasar pengolahan data menggunakan Python (pandas), termasuk membaca 
dataset, memilih kolom/baris, dan melakukan filtering pada DataFrame. 
2. Pemahaman jenis data (numerik dan kategorikal) serta komponen dataset (identifier, fitur, 
dan label/target). 
3. Pemahaman dasar kualitas data dan preprocessing (missing value, duplikat, dan outlier), 
karena EDA dilakukan pada data yang telah dibersihkan. 
4. Pemahaman dasar statistik deskriptif, khususnya mean, median, modus, kuartil, minimum, 
maksimum, standar deviasi, dan distribusi frekuensi. 
5. Kemampuan membuat grafik sederhana menggunakan matplotlib, termasuk mengatur 
judul, label sumbu, dan ukuran gambar. 
6. Pemahaman dasar konsep hubungan antarvariabel (hubungan positif dan negatif) serta 
perumusan business problem menjadi data problem. 
4.3 Tujuan Praktikum 
1. Mahasiswa mampu melakukan analisis univariat pada atribut numerik dan kategorikal 
menggunakan statistik deskriptif, distribusi frekuensi, histogram, boxplot, dan countplot. 
2. Mahasiswa mampu melakukan analisis bivariat dan multivariat untuk membandingkan 
kelompok dan melihat hubungan antaratribut menggunakan groupby, crosstab, scatter 
plot, dan boxplot berdasarkan kelompok. 
3. Mahasiswa mampu menghitung dan menginterpretasikan korelasi menggunakan matriks 
korelasi, heatmap, dan pair plot. 
4. Mahasiswa mampu memilih teknik EDA yang sesuai dengan jenis variabel dan pertanyaan 
analisis. 
5. Mahasiswa mampu menyusun narasi insight dari hasil visualisasi untuk menjawab analytical 
question.

<!-- page 2 -->
35 | H a l a m a n 
4.4 Dasar Teori 
a. Exploratory Data Analysis (EDA) 
Exploratory Data Analysis (EDA) merupakan proses untuk memahami karakteristik dan pola yang 
terdapat dalam suatu data dengan menggunakan teknik statistik deskriptif (summarization) dan 
visualisasi data. EDA dilakukan setelah data bersih dan sebelum pemodelan, yaitu pada tahap 
Data Understanding dalam CRISP-DM. Melalui EDA, seorang data analyst dapat memahami 
sebaran data, menemukan nilai yang tidak wajar, menemukan pola dan hubungan antaratribut, 
serta menemukan insight awal yang membantu pemilihan fitur dan teknik pemodelan. 
Secara umum, EDA dilakukan dengan tiga pendekatan berikut. 
• Analisis univariat (univariate analysis): menganalisis karakteristik satu variabel secara 
individual. 
• Analisis bivariat (bivariate analysis): menganalisis hubungan antara dua variabel. 
• Analisis multivariat (multivariate analysis): menganalisis hubungan atau pola yang 
melibatkan tiga variabel atau lebih secara bersamaan. 
 
b. Analisis Univariat 
Analisis univariat dilakukan terhadap setiap variabel secara terpisah untuk memahami nilai pusat, 
sebaran, bentuk distribusi, serta kemungkinan adanya outlier. Teknik yang digunakan berbeda 
untuk variabel numerik dan kategorikal. 
Jenis 
Variabel 
Teknik 
Fungsi Python 
Informasi yang Diperoleh 
Numerik 
Statistik 
deskriptif 
describe() 
Jumlah data, mean, standar deviasi, 
minimum, kuartil, dan maksimum 
Numerik 
Histogram 
sns.histplot(), 
hist() 
Bentuk distribusi dan rentang nilai 
dengan frekuensi terbanyak 
Numerik 
Boxplot 
boxplot() 
Median, kuartil, rentang sebaran, dan 
outlier 
Kategorikal 
Distribusi 
frekuensi 
value_counts() 
Jumlah data pada setiap kategori 
Kategorikal 
Countplot 
sns.countplot() 
Perbandingan frekuensi antarkategori 
secara visual

<!-- page 3 -->
36 | H a l a m a n 
c. Analisis Bivariat dan Multivariat 
Analisis bivariat dan multivariat bertujuan memahami hubungan antara satu variabel dengan 
variabel lainnya. Pemilihan teknik bergantung pada kombinasi jenis variabel yang dianalisis, 
seperti ditunjukkan pada tabel berikut. 
Kombinasi 
Variabel 
Teknik 
Fungsi Python 
Informasi yang 
Diperoleh 
Numerik – 
Numerik 
Scatter plot dan 
korelasi 
sns.scatterplot(), 
corr() 
Hubungan antara dua 
variabel numerik 
Kategorikal – 
Numerik 
Agregasi per 
kelompok (pivot tabel),  
bar plot, dan boxplot 
per kelompok 
groupby().mean(), 
plot(kind='bar'), 
boxplot(by=) 
Perbedaan nilai rata-
rata dan sebaran 
antarkelompok 
Kategorikal – 
Kategorikal 
Tabulasi silang 
pd.crosstab() 
Frekuensi atau proporsi 
suatu kategori pada 
kategori lain 
Tiga variabel atau 
lebih 
Scatter plot dengan 
hue, matriks korelasi, 
heatmap, dan pair plot 
hue=, corr(), 
sns.heatmap(), 
scatter_matrix() 
Pola hubungan banyak 
variabel sekaligus 
 
d. Korelasi 
Korelasi mengukur kekuatan dan arah hubungan linear antara dua variabel numerik. Koefisien 
korelasi Pearson (r) bernilai antara -1 sampai 1. Nilai mendekati 1 menunjukkan korelasi positif 
yang kuat (kedua variabel berbanding lurus), nilai mendekati -1 menunjukkan korelasi negatif 
yang kuat (variabel 1 berbading terbalik dengan variable 2), sedangkan nilai mendekati 0 
menunjukkan korelasi linear yang lemah atau tidak ada. Sebagai acuan, tingkat korelasi dapat 
dibaca berdasarkan nilai mutlak r berikut. Referensi interpretasi nilai korelasi koefisien Pearson 
dapat diakses di tautan ini. 
Nilai |r| 
Kekuatan Korelasi 
0,00 – 0,19 
Sangat lemah atau tidak ada relasi linear 
0,20 – 0,39 
Lemah 
0,40 – 0,59 
Sedang 
0,60 – 0,79 
Kuat 
0,80 – 1,00 
Sangat kuat

<!-- page 4 -->
37 | H a l a m a n 
Perlu diperhatikan bahwa korelasi hanya menunjukkan adanya hubungan, bukan hubungan 
sebab-akibat (korelasi bukan kausalitas). Selain itu, koefisien Pearson hanya mengukur 
hubungan linear sehingga sebaiknya dibaca bersama scatter plot. 
e. Visualisasi Data dengan matplotlib dan seaborn 
Matplotlib (modul pyplot) merupakan library dasar visualisasi di Python, sedangkan seaborn 
dibangun di atas matplotlib dan menyediakan fungsi tingkat tinggi dengan tampilan statistik yang 
lebih ringkas. Grafik yang baik memuat judul, label sumbu, legenda (jika ada lebih dari satu 
kelompok), dan ukuran gambar yang sesuai (figsize) agar mudah dibaca dan diinterpretasikan. 
Selain itu, jika ingin membuat visualisasi yang interaktif, maka grafik dapat dibuat menggunakan 
library Pyplot. 
f. Dari Visualisasi menjadi Insight 
Hasil EDA tidak berhenti pada grafik. Temuan (finding) adalah fakta yang teramati dari data, 
misalnya rata-rata IP semester 1 mahasiswa yang lulus tepat waktu lebih tinggi dibandingkan 
yang lulus tidak tepat waktu. Insight adalah makna dari temuan tersebut yang dikaitkan dengan 
business problem, misalnya IP semester awal dapat menjadi indikator awal untuk memantau risiko 
keterlambatan lulus. Insight kemudian dapat dilanjutkan menjadi rekomendasi tindakan atau 
bahan pertimbangan pada tahap pemodelan. 
4.5 Tahapan Praktikum 
Kasus: Kelulusan Mahasiswa 
Business problem: Program studi SI ingin memahami karakteristik mahasiswa dan menemukan 
informasi yang berkaitan dengan ketepatan waktu kelulusan. 
Pertanyaan analisis yang dijawab melalui praktikum ini: 
1. Bagaimana karakteristik akademik mahasiswa? 
2. Bagaimana distribusi status kelulusan? 
3. Apakah terdapat pola hubungan antara IP semester awal dan IPK saat lulus? 
4. Apakah kehadiran dan jumlah MK mengulang memiliki pola yang berbeda berdasarkan 
status kelulusan? 
5. Insight apa yang dapat diperoleh dari hasil eksplorasi data? 
 
Praktikum ini menggunakan dataset cleaned_dataset_alumni.csv. Dataset ini adalah data sintetis 
mahasiswa Program Studi Sistem Informasi yang telah melewati tahap preprocessing, dengan 
atribut sebagai berikut. 
Atribut 
Keterangan 
NIM 
Nomor induk mahasiswa (identifier) 
Tahun_Masuk 
Tahun masuk mahasiswa 
IPK_Lulus 
IPK saat lulus

<!-- page 5 -->
38 | H a l a m a n 
Atribut 
Keterangan 
IP_Sem1, IP_Sem2, IP_Sem3 
Indeks prestasi semester 1 sampai 3 
Kehadiran 
Persentase kehadiran mahasiswa (%) 
MK_Mengulang_Sem3 
Total mata kuliah mengulang sampai semester 3 
Cuti_encoded 
Pernah cuti (1 = Ya, 0 = Tidak) 
ukt_map_encoded 
Kategori UKT (1 sampai 7) 
Jalur_Masuk_mandiri, 
Jalur_Masuk_prestasi, 
Jalur_Masuk_tes 
Hasil one-hot encoding jalur masuk (mandiri, prestasi, tes) 
Kelulusan 
Status kelulusan: tepat waktu atau tidak tepat waktu (label) 
 
A. Persiapan dan Import Library 
Import seluruh library yang dibutuhkan pada praktikum ini. 
 
B. Mengenali Dataset 
1. Baca dataset, lalu tampilkan lima baris pertama dataset. 
 
2. Periksa tipe data dan dimensi dataset. Hasil kode menunjukkan dataset terdiri atas 100 baris 
dan 14 kolom, tanpa missing value karena data telah melalui tahap preprocessing. 
 
C. Analisis Univariat 
Analisis univariat dilakukan dengan menganalisis setiap variabel secara terpisah. Fungsi 
describe() menghasilkan statistik deskriptif dalam bentuk tabel yang berguna untuk memahami

<!-- page 6 -->
39 | H a l a m a n 
karakteristik dan kualitas data, termasuk mengidentifikasi missing value dan kemungkinan adanya 
outlier. 
1. Distribusi Frekuensi Atribut Kategorikal 
Kolom Kelulusan merupakan variabel kategorikal, sehingga yang diperiksa adalah distribusi 
frekuensi pada setiap kategorinya. 
a. Tampilkan ringkasan dan jumlah data pada atribut Kelulusan. 
 
b. Periksa distribusi frekuensi atribut Cuti_encoded (1 = pernah cuti, 0 = tidak pernah cuti). 
 
2. Distribusi Status Kelulusan (Countplot) 
Visualisasikan distribusi frekuensi status kelulusan untuk menjawab pertanyaan: Bagaimana 
distribusi status kelulusan mahasiswa? 
 
 
Gambar 4.1 Distribusi Status Kelulusan

<!-- page 7 -->
40 | H a l a m a n 
3. Distribusi IPK Lulusan (Histogram) 
Gunakan histogram untuk menjawab pertanyaan: Bagaimana distribusi nilai IPK lulusan, dan pada 
rentang IPK berapa lulusan terbanyak berada? 
 
 
Gambar 4.2 Distribusi IPK Lulusan 
4. Sebaran Kehadiran Mahasiswa (Boxplot) 
Gunakan boxplot untuk melihat sebaran data kehadiran mahasiswa. Boxplot menyajikan 
informasi median, kuartil, dan kemungkinan outlier pada atribut Kehadiran.

<!-- page 8 -->
41 | H a l a m a n 
 
Gambar 4.3 Boxplot Kehadiran Mahasiswa 
5. Merumuskan Temuan dari hasil Analisis Univariat 
Berdasarkan hasil langkah 1 sampai 4, tuliskan temuan pada sebuah cell Markdown/Text.
 
6. Plot Beberapa Variabel Sekaligus 
a. Tampilkan histogram seluruh atribut numerik sekaligus.

<!-- page 9 -->
42 | H a l a m a n 
 
Gambar 4.4 Histogram Seluruh Atribut Numerik 
Membuat histogram seluruh atribut dalam satu plot dapat memudahkan pembacaan data 
secara menyeluruh. 
b. Tampilkan boxplot IP semester 1 sampai 3 dalam satu grafik agar sebarannya mudah 
dibandingkan. 
 
 
Gambar 4.5 Boxplot IP Semester 1 sampai 3

<!-- page 10 -->
43 | H a l a m a n 
 
D. Analisis Bivariat 
Pada analisis ini kita berusaha memahami dan mengidentifikasi hubungan antara satu variabel 
dengan variabel lainnya. Analisis melibatkan dua variabel secara bersamaan untuk menemukan 
pola, hubungan, atau kecenderungan yang terdapat dalam data. 
1. Rata-rata Atribut Numerik Berdasarkan Status Kelulusan 
Bagaimana rata-rata IP, kehadiran, dan jumlah MK mengulang mahasiswa berdasarkan status 
kelulusannya? Gunakan groupby() untuk menghitung rata-rata setiap atribut pada masing-
masing kelompok Kelulusan. 
 
Contoh hasil (dibulatkan dua angka di belakang koma): 
 
Temuan : 
Berdasarkan pivot tabel yang dihasilkan, seorang data analyst dapat menemukan bahwa rata-
rata performa akademik mahasiswa yang lulus tepat waktu lebih baik dibandingkan dengan 
mahasiswa yang lulus tidak tepat waktu. 
2. Proporsi Status Kelulusan Berdasarkan Tahun Masuk 
Tabulasi silang (crosstab) antara dua atribut kategorikal digunakan untuk menjawab pertanyaan: 
Berapa proporsi status kelulusan mahasiswa berdasarkan tahun masuk? Parameter

<!-- page 11 -->
44 | H a l a m a n 
normalize='index' menghasilkan proporsi pada setiap baris (tahun masuk), hasil proporsi dikali 
dengan 100 untuk mendapatkan nilai dalam bentuk persentase. 
 
Contoh hasil (dalam persen): 
 
Temuan : 
Tabel menunjukkan bahwa terjadi peningkatan jumlah kelulusan Tingkat waktu berdasarkan 
tahun masuk mahasiswa, meskipun jumlah mahasiswa yang lulus tidak tepat waktu masih lebih 
banyak. 
 
3. Hubungan IP Semester 1 dan IPK Lulus (Scatter Plot) 
Apakah ada hubungannya antara performa akademik awal dan IPK Lulus? Hubungan antara dua 
variabel numerik dapat dilihat menggunakan scatter plot.

<!-- page 12 -->
45 | H a l a m a n 
 
Gambar 4.6 Scatter Plot IP Semester 1 vs IPK Lulus 
 
Temuan : 
Terdapat hubungan antara IP semester 1 dan IPK lulus, yaitu semakin tinggi IP Semester 1 
mahasiswa maka IPK saat lulusnya cenderung lebih tinggi, begitupun sebaliknya. 
4. Perbandingan Rata-rata IP Berdasarkan Status Kelulusan (Bar Plot) 
Bagaimana perbandingan rata-rata IPS mahasiswa berdasarkan status kelulusan?

<!-- page 13 -->
46 | H a l a m a n 
 
Gambar 4.7 Rata-rata IP Semester 1 sampai 3 Berdasarkan Status Kelulusan 
Temuan : 
Mahasiwa yang lulus tepat waktu memiliki rata-rata IPS yang lebih tinggi dibadingkan dengan 
mahasiswa yang terlambat lulus. Selain itu, rata-rata IP semester mahasiswa lulus tepat waktu 
cenderung meningkat dari semester 1 hingga 3, sedangkan pada mahasiswa yang lulus terlambat 
rata-rata IP semesternya cenderung sama. 
5. Perbandingan sebaran IPK Lulus mahasiswa berdasarkan status kelulusan 
Apakah yang membedakan mahasiswa yang lulus tepat waktu dan terlambat berdasarkan IPK 
Lulusnya?

<!-- page 14 -->
47 | H a l a m a n 
 
Gambar 4.8 Perbandingan Sebaran IPK Lulus berdasarkan Status Kelulusan 
Temuan : 
IPK lulus mahasiswa tepat waktu cenderung lebih tinggi dibandingkan dengan tidak tepat waktu. 
Hal ini terlihat dari median IPK kelompok lulus tepat waktu sekitar 3.4, sedangkan tidak tepat 
waktu menunjukkan nilai sekitar 3.05. IPK mahasiswa yang lulus tepat waktu juga memiliki 
rentang IPK Lulus yang lebih tinggi yaitu 3.0 hingga 3.8, sedangkan mahasiswa yang lulus tidak 
tepat waktu memiliki rentang IPK sekitar 2.7 hingga 3.5. Terdapat anomali pada data yaitu 
terdapat 1 mahasiswa dengan IPK di bawah 2.8 yang lulus tepat waktu, dan 1 mahasiswa dengan 
IPK di atas 3.8 namun lulus tidak tepat waktu.  
E. Analisis Multivariat 
Pada analisis ini kita berusaha menganalisis dengan melibatkan tiga atau lebih variable untuk 
menemukan pola, hubungan, atau kecenderungan yang terdapat dalam data. 
1. Scatter Plot Berdasarkan Status Kelulusan 
Tambahkan parameter hue untuk mewarnai titik berdasarkan status kelulusan, sehingga tiga 
variabel dapat dilihat sekaligus dalam satu grafik.

<!-- page 15 -->
48 | H a l a m a n 
 
Gambar 4.9 Scatter Plot IP Semester 1 vs IPK Lulus Berdasarkan Status Kelulusan 
Temuan : 
Mahasiswa yang lulus tepat waktu cenderung memiliki IPK Lulus dan IP Semester 1 yang lebih 
tinggi dibandingkan dengan mahasiswa yang terlambat lulus.  
 
2. Scatter Plot dengan mempertimbangkan kehadiran dan status kelulusan. 
Bagaimana hubungan IP semester 1 dan IPK lulus jika sekaligus mempertimbangkan kehadiran 
dan status kelulusan? 
Tambahkan parameter size untuk mengatur ukuran titik (dot) berdasarkan persentase kehadiran, 
sehingga empat variabel dapat dilihat sekaligus dalam satu grafik.

<!-- page 16 -->
49 | H a l a m a n 
 
Gambar 4.10 Scatter Plot IP Semester 1 vs IPK Lulus Berdasarkan Kehadiran dan Status Kelulusan 
Temuan : 
Mahasiswa yang lulus tepat waktu cenderung memiliki IPK Lulus dan IP Semester 1 yang lebih 
tinggi dibandingkan dengan mahasiswa yang terlambat lulus. Namun, tingkat kehadiran 
cenderung tidak terlalu berpengaruh ke status kelulusan maupun performa akademik. 
E. Matriks Korelasi 
Fungsi corr() menggunakan koefisien korelasi Pearson yang bernilai antara -1 sampai 1. Nilai 
mendekati -1 menunjukkan korelasi negatif yang kuat, nilai mendekati 1 menunjukkan korelasi 
positif yang kuat, dan nilai mendekati 0 menunjukkan korelasi linear yang lemah atau tidak ada. 
1. Membuat Matriks Korelasi 
Buat matriks korelasi untuk lima atribut numerik. Perhatikan bahwa variabel attr_num didefinisikan 
ulang pada langkah ini.

<!-- page 17 -->
50 | H a l a m a n 
Contoh hasil (dibulatkan dua angka di belakang koma): 
 
2. Heatmap Matriks Korelasi 
Visualisasikan matriks korelasi menggunakan heatmap seaborn. Parameter annot=True 
menampilkan nilai korelasi pada setiap sel, sedangkan cmap mengatur skema warna. 
 
 
Gambar 4.11 Heatmap Matriks Korelasi

<!-- page 18 -->
51 | H a l a m a n 
Amati heatmap tersebut, kemudian tentukan atribut yang memiliki korelasi paling kuat dengan 
IPK_Lulus serta arah hubungannya (positif atau negatif). 
F. Pair Plot 
Pair plot digunakan untuk memahami hubungan antarvariabel dengan melihat distribusi dan 
interaksi dari setiap pasangan variabel. Fungsi scatter_matrix() membuat matriks scatter plot 
yang memperlihatkan pola hubungan, kecenderungan, pengelompokan (cluster), serta 
kemungkinan outlier. Variabel attr_num yang digunakan adalah lima atribut numerik pada langkah 
E.1. 
 
 
Gambar 4.12 Pair Plot Lima Atribut Numerik

<!-- page 19 -->
G. Merangkum Insight 
Rangkum hasil eksplorasi data pada sebuah cell Markdown/Text untuk memperoleh insight yang 
dikaitkan dengan business problem.
