---
source: moodle-prac.labsi.web.id/course-112/praktik-mandiri-6-assignment-Modul_20Praktikum_20VI_20Praktik_20Mandiri.pdf
type: modul
course_id: 112
title: praktik-mandiri-6-assignment-Modul_20Praktikum_20VI_20Praktik_20Mandiri
pages: 3
---

# praktik-mandiri-6-assignment-Modul_20Praktikum_20VI_20Praktik_20Mandiri

<!-- page 1 -->
80 | H a l a m a n 
6.6 Praktik Mandiri 
Pada praktik mandiri ini, anda akan membangun model Decision Tree untuk memprediksi 
mahasiswa drop out menggunakan dataset Predict Students' Dropout and Academic Success 
dari 
UCI 
Machine 
Learning 
Repository 
(https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success). 
Dataset berisi 4.424 data mahasiswa dengan 36 atribut (antara lain data demografi, sosial-
ekonomi, makroekonomi, dan performa akademik) serta label Target yang terdiri atas tiga kelas, 
yaitu Dropout, Enrolled, dan Graduate. Deskripsi setiap atribut dataset dapat diperoleh di 
halaman dataset UCI Machine Learning Repository. 
1. Train-Test-Evaluasi Tanpa Pruning 
Muat dataset students_dropout_and_academic_success.csv, lalu lengkapi bagian yang masih 
kosong (____) pada kerangka kode berikut. Gunakan proporsi 80% data latih dan 20% data uji. 
# Baca Data 
df_students_profile = pd.read_csv('students_dropout_and_academic_success.csv') 
display(df_students_profile.head()) 
 
# Menentukan fitur dan label/target 
X_students = df_students_profile.drop([___], axis=1) 
y_students = df_students_profile[___] 
 
# Membagi data latin dan uji 
X_train, X_test, y_train, y_test = ___(___, ___, test_size=___, stratify=y, random_state=42) 
 
# Buat model 
model_dtc = DecisionTreeClassifier(criterion='entropy', random_state=42) 
 
# Latih model 
model_dtc.___(___, ___) 
 
# Pengujian Model 
y_train_pred = model_dtc.___(X_train) 
y_test_pred = model_dtc.___(X_test) 
 
# Hasil prediksi 
df_hasil = pd.DataFrame({ 
    'Target_aktual': y_test, 
    'Target_prediksi': y_test_pred 
}) 
 
display(df_hasil.head()) 
# Tampilkan kedalaman dan jumlah leaf node 
print("Kedalaman pohon : ", ___.___) 
print("Jumlah leaf node : ", ___.___) 
# Evaluasi model

<!-- page 2 -->
81 | H a l a m a n 
print("\nTrain accuracy:", accuracy_score(___, ___)*100) 
print("Test accuracy:", accuracy_score(___, ___)*100) 
 
skor = cross_val_score(model_dtc, X, y, scoring='accuracy' ,cv=5) 
 
print("\nAkurasi tiap fold:", skor.round(2)) 
print("Akurasi rata-rata:", skor.mean().round(2)) 
 
2. Eksperimen Overfitting dengan Pruning 
Lengkapi kerangka kode berikut untuk menguji beberapa nilai max_depth sekaligus. Hasil setiap 
kedalaman ditampung pada hasil_evaluasi dan ditampilkan dalam bentuk DataFrame. 
hasil_evaluasi = [] # Menampung hasil evaluasi 
 
depth_range = np.array([1,2,3,4,5,6,7,8,9,10,11,12,13,14,None]) 
 
for depth in depth_range: 
    # Buat model 
    ___ 
 
    # Latih model 
    ___ 
      
    # Menguji model dengan data latih dan uji 
    ___ 
 
    # Jumlah node leaf 
    ___  
     
    # Hitung akurasi prediksi data latih dan uji 
    ___ 
     
    # Cross Validation 
    ___ 
     
    hasil_evaluasi.append({ 
        'max_depth': ___, 
        'total_leaf_node': ___, 
        'train_acc_percent': ___, 
        'test_acc_percent': ___, 
        'akurasi_per_fold' : ___, 
        'akurasi_mean_cv': ___ 
    }) 
 
# Hasil Evaluasi 
hasil_evaluasi_df = pd.DataFrame(hasil_evaluasi) 
display(hasil_evaluasi_df) 
 
Setelah kerangka kode dilengkapi dan dijalankan, kerjakan tugas berikut. 
1. Tampilkan lima baris pertama, dimensi dataset, dan distribusi kelas pada kolom Target. 
2. Tuliskan atribut yang digunakan sebagai fitur dan atribut yang digunakan sebagai label. 
Berapa jumlah data latih dan data uji yang dihasilkan?

<!-- page 3 -->
82 | H a l a m a n 
3. Tuliskan kedalaman pohon dan jumlah leaf node untuk model tanpa pruning. 
4. Tampilkan akurasi data latih, akurasi data uji, dan hasil 5-fold cross-validation untuk model 
tanpa pruning. Apakah terdapat indikasi overfitting? Jelaskan berdasarkan selisih akurasi data 
latih dan data uji. 
5. Gunakan 15 nilai max_depth (1-14, termasuk None) pada eksperimen pruning, lalu tampilkan 
hasil_evaluasi_df. 
6. Tentukan kedalaman pohon yang paling optimal dan jelaskan alasannya. 
7. Tuliskan kesimpulan (minimal 3 kalimat) mengenai hubungan antara kedalaman pohon, 
overfitting, dan kemampuan generalisasi model. 
6.7 Tugas Praktikum 
Tugas akan diberikan saat pelaksanaan praktikum.
