---
source: moodle-prac.labsi.web.id/course-112/tugas-praktikum-8-assignment-Tugas_20Praktikum_208_20DM.pdf
type: modul
course_id: 112
title: tugas-praktikum-8-assignment-Tugas_20Praktikum_208_20DM
pages: 2
---

# tugas-praktikum-8-assignment-Tugas_20Praktikum_208_20DM

<!-- page 1 -->
8.6 Tugas Praktikum 
Kerjakan tugas praktikum berikut secara mandiri menggunakan Orange Data Mining dan susun hasilnya ke 
dalam laporan praktikum beserta screenshot setiap tahapan workflow: 
1. Pencarian Dataset 
a. Gunakan dataset mentah yang berbeda untuk setiap mahasiswa, minimal 1000 baris dan 5 
kolom. Tidak boleh menggunakan dataset buatan AI. 
b. Dataset dapat diperoleh dari Kaggle, UCI Machine Learning Repository, Hugging Face, atau 
sumber data terbuka lainnya. 
c. Anda dapat menggunakan dataset dari tugas praktikum sebelumnya, pastikan memiliki atribut 
yang sesuai untuk dilakukan clustering. 
d. Apabila dataset masih memiliki masalah kualitas data (missing value, kolom ID, atau atribut 
kategorikal), lakukan pembersihan dan transformasi data terlebih dahulu menggunakan widget 
Select Columns, Impute, dan Continuize. 
2. Deskripsi Dataset dan Perumusan Masalah 
a. Jelaskan isi dataset (sumber dataset, jumlah baris dan kolom, nama atribut, serta jenis datanya 
menggunakan widget Column/Feature Statistics). 
b. Jelaskan business problem dan data problem yang dapat diselesaikan dengan teknik clustering 
pada dataset tersebut. 
3. Preprocessing Data 
Lakukan pemilihan fitur menggunakan widget Select Columns dan lakukan scaling/standardisasi 
menggunakan widget Preprocess apabila skala nilai setiap atribut berbeda. 
4. Penentuan Jumlah Cluster 
a. Gunakan evaluasi Silhouette Score pada widget k-Means atau pembacaan dendrogram pada 
widget Hierarchical Clustering untuk menentukan jumlah cluster optimal. 
b. Jelaskan alasan pemilihan jumlah cluster tersebut. 
5. Clustering 
Lakukan clustering menggunakan widget k-Means atau Hierarchical Clustering sesuai jumlah cluster 
yang telah ditentukan, serta cantumkan parameter yang digunakan. 
6. Hasil Clustering 
Tampilkan jumlah anggota setiap cluster menggunakan widget Distributions, profil cluster 
menggunakan widget Group By dan Data Table, serta visualisasi sebaran anggota cluster 
menggunakan widget Scatter Plot. 
7. Analisis dan Interpretasi 
Analisis hasil clustering: tentukan label untuk setiap cluster, interpretasikan masing-masing cluster 
berdasarkan profilnya, dan jelaskan bagaimana hasil cluster tersebut dapat digunakan untuk 
pengambilan keputusan (kebutuhan dan tindak lanjut). 
8. Evaluasi Algoritma

<!-- page 2 -->
Evaluasi kualitas clustering dari algoritma yang dipilih menggunakan widget Silhouette Plot dan 
jelaskan apakah algoritma tersebut sudah cukup baik digunakan pada dataset Anda (didukung nilai 
Silhouette Score dan kesesuaian interpretasi cluster).
