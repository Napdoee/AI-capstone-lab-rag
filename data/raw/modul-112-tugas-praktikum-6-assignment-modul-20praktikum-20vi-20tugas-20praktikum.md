---
source: moodle-prac.labsi.web.id/course-112/tugas-praktikum-6-assignment-Modul_20Praktikum_20VI_20Tugas_20Praktikum.pdf
type: modul
course_id: 112
title: tugas-praktikum-6-assignment-Modul_20Praktikum_20VI_20Tugas_20Praktikum
pages: 2
---

# tugas-praktikum-6-assignment-Modul_20Praktikum_20VI_20Tugas_20Praktikum

<!-- page 1 -->
37 | H a l a m a n 
6.6 Tugas Praktikum 
1. Pencarian Dataset 
a. Carilah dataset baru yang sesuai untuk kasus klasifikasi (setiap mahasiswa berbeda 
dan tidak boleh sama dengan dataset yang telah digunakan pada praktikum ini). 
b. Syarat: label berupa data kategorikal (dua kelas atau lebih), minimal 500 baris, dan 
minimal 8 atribut yang dapat digunakan sebagai fitur. 
c. Dataset dapat diperoleh di Kaggle, UCI Machine Learning Repository, Hugging Face, 
atau sumber data lainnya. 
d. Apabila dataset masih memiliki masalah kualitas data, lakukan pembersihan dan 
transformasi data (misalnya encoding atribut kategorikal) terlebih dahulu. 
2. Perumusan Masalah 
a. Tuliskan deskripsi dataset, business problem, dan data problem yang dapat 
diselesaikan dengan dataset tersebut. 
b. Tentukan label dan fitur. Apabila terddapat atribut yang dikeluarkan dari fitur (misalnya 
identifier atau atribut yang berpotensi menyebabkan data leakage), jelaskan atribut 
tersebut beserta alasannya.

<!-- page 2 -->
3. Eksplorasi dan Persiapan Data 
a. Tampilkan ukuran dataset, tipe data, dan distribusi kelas label (periksa apakah kelas 
seimbang atau tidak). 
b. Lakukan persiapan data yang diperlukan agar seluruh fitur berbentuk numerik. 
4. Pemodelan Decision Tree 
a. Bagi data menjadi data latih dan data uji (disarankan 80:20 dengan stratify pada label 
dan random_state tertentu). 
b. Bangun model DecisionTreeClassifier tanpa pruning, lalu tampilkan visualisasi pohon 
dan aturan klasifikasinya (apabila pohon terlalu besar, batasi tampilan pada kedalaman 
tertentu, atur parameter max_depth pada fungsi visualisasi tree). 
c. Tampilkan kedalaman pohon dan jumlah leaf node. 
d. Tuliskan minimal 3 aturan klasifikasi dalam bahasa sehari-hari. 
5. Evaluasi Model 
a. Tampilkan akurasi data latih dan data uji. 
b. Jelaskan apakah model mengalami overfitting berdasarkan selisih akurasi data latih dan 
data uji. 
6. Pruning dan Cross-Validation 
a. Lakukan eksperimen dengan minimal 7 nilai max_depth (termasuk None) dan sajikan 
hasilnya dalam tabel yang memuat depth, total leaf node, akurasi data latih, akurasi data 
uji, dan rata-rata akurasi 5-fold cross-validation. 
b. Tentukan kedalaman pohon yang paling optimal beserta alasannya. 
7. Analisis dan Kesimpulan 
a. Analisis pengaruh kedalaman pohon terhadap overfitting dan kemampuan generalisasi 
model. 
b. Bandingkan model tanpa pruning dan model dengan kedalaman optimal, serta berikan 
kesimpulan.
