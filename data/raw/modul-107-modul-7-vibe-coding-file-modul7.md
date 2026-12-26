---
source: moodle-prac.labsi.web.id/course-107/modul-7-vibe-coding-file-Modul7.pdf
type: modul
course_id: 107
title: modul-7-vibe-coding-file-Modul7
pages: 12
---

# modul-7-vibe-coding-file-Modul7

<!-- page 1 -->
54 
 
Modul Praktikum 7:Vibe Coding 
1. Deskripsi 
Modul ini memperkenalkan pendekatan Vibe Coding dalam membangun aplikasi web Sistem 
Pendukung Keputusan (SPK). Praktikan mempelajari cara menginstruksikan AI (misalnya 
ChatGPT, Claude, atau AI code editor) menggunakan bahasa natural (prompting) untuk 
merancang antarmuka (UI), menyisipkan logika perhitungan metode SAW, dan melakukan 
debugging tanpa menulis kode dari nol. Karena AI dapat menghasilkan perhitungan yang 
tampak meyakinkan tetapi keliru, hasil aplikasi wajib divalidasi terhadap perhitungan manual 
yang dikerjakan pada modul sebelumnya (Modul 3 dan Modul 4). 
Tool yang diperlukan: 
• Laptop dengan koneksi internet (untuk mengakses AI Assistant pada tahap praktik 
tertuntun) 
• Text editor: Visual Studio Code, Cursor, atau Sublime Text 
• Peramban web (Google Chrome, Microsoft Edge, atau Mozilla Firefox) 
• Akun AI Assistant (ChatGPT, Claude, atau sejenisnya) 
• Kalkulator atau Microsoft Excel untuk perhitungan manual pembanding 
Aturan penggunaan AI: 
• Praktik Tertuntun: AI wajib dipakai sebagai alat utama pembuatan kode, sesuai prompt 
yang tercantum pada modul. Perhitungan manual pembanding tetap dikerjakan sendiri 
tanpa AI. 
• Praktik Mandiri: AI boleh dipakai untuk membuat dan memperbaiki aplikasi. Praktikan 
wajib mencatat setiap prompt yang digunakan dan memvalidasi hasil dengan 
perhitungan manual. 
• Tugas Praktikum: aturan penggunaan AI ditetapkan oleh Asisten pada saat pelaksanaan 
di Lab dan dinyatakan sebelum pengerjaan dimulai. 
2. Syarat Kompetensi 
Sebelum mengikuti modul ini, praktikan harus memiliki: 
• Pemahaman metode SAW, khususnya rumus normalisasi Benefit dan Cost serta 
perhitungan nilai preferensi (Modul 3 dan Modul 4). 
• Kemampuan menghitung SAW secara manual atau dengan Microsoft Excel sebagai 
pembanding hasil aplikasi. 
• Pemahaman dasar struktur halaman web (HTML sebagai struktur, CSS sebagai 
tampilan, JavaScript sebagai logika). Kemampuan menulis kode dari nol tidak 
disyaratkan.

<!-- page 2 -->
55 
• Kemampuan mengelola berkas dan folder di komputer serta menjalankan berkas HTML 
pada peramban. 
3. Standar Kompetensi 
Setelah menyelesaikan modul ini, praktikan mampu: 
• Menjelaskan pengertian Vibe Coding dan perbedaannya dengan pemrograman 
konvensional. 
• Menyusun prompt terstruktur yang memuat peran dan teknologi, konteks desain, data 
kriteria dan alternatif, serta aturan algoritma. 
• Membangun aplikasi web SPK satu halaman (Single Page Application) secara bertahap, 
dari kerangka UI hingga logika SAW. 
• Memvalidasi keluaran AI dengan membandingkannya terhadap perhitungan manual. 
• Memperbaiki kesalahan logika melalui prompt perbaikan yang spesifik dan memuat 
rumus yang benar. 
• Menyempurnakan antarmuka dan interaksi melalui prompt penyesuaian (vibe 
adjustment). 
4. Dasar Teori  
a. Pengembangan Aplikasi Web dengan Bantuan Large Language Model 
Pembuatan aplikasi berbasis web saat ini dapat diakselerasi dengan bantuan Large 
Language Model (LLM), yaitu model kecerdasan buatan yang dilatih pada data teks dan kode 
dalam jumlah besar sehingga mampu menghasilkan kode dari deskripsi berbahasa natural. 
Pada pengembangan konvensional, seluruh sintaks ditulis manual oleh pengembang. Pada 
pengembangan dengan LLM, pengembang menyampaikan kebutuhan, sedangkan model 
menyusun kode yang memenuhi kebutuhan tersebut. 
Dalam konteks SPK, kemampuan ini membawa peluang sekaligus risiko. Peluangnya, 
antarmuka dan kerangka aplikasi dapat dibuat dalam hitungan menit. Risikonya, SPK 
merupakan sistem yang keluarannya berupa rekomendasi keputusan, sehingga kesalahan kecil 
pada rumus dapat mengubah peringkat dan menghasilkan rekomendasi yang keliru. Oleh 
karena itu, praktikan tidak hanya dituntut menghasilkan antarmuka, tetapi juga memastikan 
algoritma matematika berjalan dengan presisi. 
b. Pengertian Vibe Coding 
Vibe Coding adalah istilah untuk proses pengembangan perangkat lunak ketika 
pengembang menuliskan ide, logika, dan nuansa (vibe) yang diinginkan menggunakan bahasa 
natural, kemudian AI bertugas menulis dan menyusun kode sintaksnya. Fokus pengembang 
bergeser dari "menulis kode" menjadi "mengarahkan dan memvalidasi" hasil kerja AI. 
Pergeseran peran tersebut dapat dirangkum sebagai berikut. 
Aspek
Pemrograman Konvensional
Vibe Coding
Pekerjaan utama 
Menulis sintaks kode baris demi 
baris
Menjelaskan kebutuhan dan 
memverifikasi hasil
Keluaran 
pengembang
Kode sumber 
Prompt dan keputusan evaluasi

<!-- page 3 -->
56 
Aspek
Pemrograman Konvensional
Vibe Coding
Keahlian kunci 
Penguasaan bahasa dan pustaka 
pemrograman 
Kejelasan instruksi, pemahaman 
domain, dan kemampuan 
validasi
Cara memperbaiki 
kesalahan 
Mengubah kode secara langsung 
Memberi prompt perbaikan yang 
menjelaskan letak dan sebab 
kesalahan
Risiko utama 
Kesalahan sintaks dan logika 
buatan sendiri 
Kesalahan logika yang 
tersembunyi di balik kode yang 
tampak benar
Peran pemahaman 
domain 
Dibutuhkan 
Dibutuhkan lebih besar, karena 
menjadi satu-satunya alat untuk 
menilai kebenaran hasil
 
c. Struktur Prompting untuk SPK 
Prompt yang diberikan secara sembarangan cenderung menghasilkan aplikasi yang 
tidak sesuai kebutuhan atau berisi rumus yang keliru. Agar aplikasi SPK akurat, prompt harus 
memuat empat komponen berikut. 
No
Komponen
Fungsi
Contoh pada modul ini
1 
Peran AI dan 
teknologi 
Menentukan konteks kerja 
dan batasan teknis 
"Aplikasi web Single Page 
Application, HTML, CSS, 
dan JavaScript murni dalam 
satu file"
2 
Konteks desain 
(vibe) 
Menentukan nuansa visual 
dan pengalaman pengguna 
"Modern, minimalis, gaya 
Apple, dominasi putih dan 
abu-abu, sudut melengkung, 
shadow lembut"
3 
Data kriteria dan 
alternatif 
Memberi data yang akan 
diproses, lengkap dengan 
jenis dan bobot 
"Harga (Cost, 30%), RAM 
(Benefit, 40%), Storage 
(Benefit, 30%), 5 data 
dummy laptop"
4 
Aturan algoritma 
Menetapkan rumus agar 
tidak ditebak oleh AI 
"Normalisasi Cost = nilai 
minimum dibagi nilai 
alternatif saat ini"
 
Prompt yang tidak memuat komponen keempat berisiko tinggi. Ketika rumus tidak 
dinyatakan, AI memilih rumus menurut pola yang ia kenal, dan pola tersebut tidak selalu sama 
dengan rumus SAW yang dipelajari pada praktikum. 
d. Pendekatan Iteratif: UI Dahulu, Logika Kemudian 
Instruksi sebaiknya tidak diberikan sekaligus. Pendekatan bertahap memberikan tiga 
keuntungan. 
1. Kesalahan mudah dilacak. Jika seluruh aplikasi dibuat dalam satu prompt dan 
hasilnya keliru, sulit diketahui apakah masalah berasal dari tampilan atau dari rumus.

<!-- page 4 -->
57 
2. Hasil tiap tahap dapat diuji. Kerangka UI diuji dahulu di peramban sebelum logika 
ditambahkan. 
3. Prompt lebih ringkas dan fokus. Setiap prompt memiliki satu tujuan yang jelas. 
 
e. Metode SAW sebagai Aturan Algoritma (Pengingat) 
Aturan yang dimasukkan ke dalam prompt dan yang harus divalidasi adalah metode 
SAW yang telah dipelajari pada Modul 3 dan Modul 4. 
• Normalisasi kriteria Benefit: r = x / nilai maksimum kolom. 
• Normalisasi kriteria Cost: r = nilai minimum kolom / x. 
• Nilai preferensi: V = jumlah dari (bobot x r) untuk seluruh kriteria. 
• Alternatif dengan V terbesar menjadi peringkat 1. 
Kriteria Cost menjadi sumber kesalahan yang paling sering pada keluaran AI. Kesalahan 
yang lazim adalah memakai rumus Benefit (x dibagi maksimum) untuk Cost, sehingga 
alternatif yang mahal justru mendapat nilai normalisasi lebih tinggi. 
 
f. Validasi dan Debugging Melalui Prompt 
Debugging pada Vibe Coding dilakukan tanpa menyentuh kode secara langsung. Prompt 
perbaikan yang efektif memuat tiga unsur: 
1. Lokasi masalah: kriteria atau fungsi yang bermasalah (misalnya "kriteria Harga 
(Cost)"). 
2. Rumus yang benar: rumus dinyatakan secara eksplisit. 
3. Permintaan keluaran: meminta kode lengkap yang telah diperbarui, agar dapat disalin 
utuh. 
Validasi dilakukan dengan membandingkan keluaran aplikasi (matriks normalisasi, nilai 
V, dan peringkat) terhadap perhitungan manual untuk data yang sama. Apabila nilai 
normalisasi satu kolom berbeda, kesalahan berada pada kolom tersebut. Apabila normalisasi 
sama tetapi V berbeda, kesalahan berada pada pembobotan atau penjumlahan. 
g. Vibe Adjustment 
Vibe adjustment adalah penyempurnaan tampilan dan interaksi setelah logika 
dinyatakan benar. Urutan ini penting: penyesuaian visual tidak boleh dilakukan sebelum 
logika tervalidasi, karena perubahan visual dapat ikut mengubah kode perhitungan dan 
menyamarkan kesalahan. Contoh penyesuaian: transisi halus saat tabel hasil muncul dan 
penyorotan baris peringkat 1 dengan warna yang konsisten dengan tema. 
 
5. Praktik Tertuntun 
Kasus: Pemilihan laptop dengan metode SAW. Kriteria: Harga (Cost, bobot 30 persen, satuan 
juta rupiah), RAM (Benefit, bobot 40 persen, satuan GB), dan Storage (Benefit, bobot 30 
persen, satuan GB). 
Catatan: data dummy pada Langkah 1 dipakai sebagai acuan perhitungan manual dan sebagai 
data yang diminta pada prompt kedua. Nilai pada kolom Harga, RAM, dan Storage harus 
dimasukkan sama persis ke dalam aplikasi agar hasil dapat dibandingkan.

<!-- page 5 -->
58 
Langkah 1 – Hitung SAW Secara Manual (Pra-Praktikum) 
Hitung terlebih dahulu hasil yang diharapkan sebelum membuat aplikasi, karena hasil ini 
menjadi pembanding saat debugging. 
Alternatif 
Harga (juta) 
RAM (GB) 
Storage (GB) 
Laptop A 
8 
8 
256 
Laptop B 
10 
16 
512 
Laptop C 
12 
16 
512 
Laptop D 
7 
8 
512 
Laptop E 
15 
32 
1024 
 
Nilai pembanding normalisasi: Harga minimum = 7, RAM maksimum = 32, Storage 
maksimum = 1024. 
Matriks normalisasi (R): 
Alternatif
Harga (Cost) = 7 / x
RAM (Benefit) = x / 
32 
Storage (Benefit) = x / 1024 
Laptop A 
0,875 
0,25 
0,25 
Laptop B 
0,7 
0,5 
0,5 
Laptop C 
0,583 
0,5 
0,5 
Laptop D 
1 
0,25 
0,5 
Laptop E 
0,467 
1 
1 
 
Nilai preferensi (V = 0,3 x Harga + 0,4 x RAM + 0,3 x Storage): 
Alternatif 
Perhitungan 
V 
Peringkat 
Laptop A 
(0,3 x 0,875) + (0,4 x 0,25) + (0,3 x 0,25) 
0,4375 5 
Laptop B 
(0,3 x 0,7) + (0,4 x 0,5) + (0,3 x 0,5) 
0,5600 2 
Laptop C 
(0,3 x 0,583) + (0,4 x 0,5) + (0,3 x 0,5) 
0,5250 4

<!-- page 6 -->
59 
Alternatif 
Perhitungan 
V 
Peringkat 
Laptop D 
(0,3 x 1) + (0,4 x 0,25) + (0,3 x 0,5) 
0,5500 3 
Laptop E 
(0,3 x 0,467) + (0,4 x 1) + (0,3 x 1) 
0,8400 1 
 
Output Langkah 1: peringkat yang benar adalah E, B, D, C, A. Catat tabel ini karena akan 
dibandingkan dengan keluaran aplikasi pada Langkah 7. 
Langkah 2 – Siapkan Folder dan Berkas Kerja 
1. Buka direktori kerja lokal (misalnya folder Documents atau Desktop). 
2. Buat folder baru bernama Praktikum_VibeCoding. 
3. Buka text editor (VS Code, Cursor, atau Sublime Text), lalu arahkan ke folder tersebut 
(VS Code: File, Open Folder). 
4. Buat berkas baru bernama index.html. 
Output Langkah 2: folder Praktikum_VibeCoding berisi satu berkas kosong bernama 
index.html. 
Langkah 3 – Prompt 1: Membuat Kerangka UI 
Buka peramban dan akses AI Assistant (ChatGPT atau Claude). Masukkan prompt pertama 
berikut. 
Saya ingin membuat aplikasi web Single Page Application (SPA) untuk Sistem Pendukung 
Keputusan pemilihan laptop. Teknologi: HTML, CSS, dan JavaScript murni dalam satu 
file. Vibe desain: Modern, minimalis, menggunakan gaya antarmuka Apple (dominasi 
putih, abu-abu, sudut melengkung, shadow lembut). Buatkan kerangka UI-nya terlebih 
dahulu, yang memiliki form input data, tabel kriteria, dan tabel hasil. Jangan masukkan 
logikanya dulu. 
Periksa bahwa prompt ini memuat komponen peran dan teknologi (SPA, HTML, CSS, 
JavaScript murni) dan konteks desain (gaya Apple). Komponen data dan algoritma sengaja 
belum disertakan karena baru dibutuhkan pada Prompt 2. 
Output Langkah 3: AI memberikan satu blok kode HTML lengkap yang berisi form input, 
tabel kriteria, dan tabel hasil (masih kosong atau berisi contoh statis).

<!-- page 7 -->
60 
Langkah 4 – Salin Kode dan Jalankan Kerangka UI 
1. Salin seluruh kode yang diberikan AI, dari tag awal <!DOCTYPE html> sampai tag 
penutup </html>. 
2. Tempel ke berkas index.html, lalu simpan (Ctrl + S). 
3. Jalankan berkas dengan klik ganda pada index.html, atau klik kanan lalu Open with 
peramban. 
4. Amati tampilan: pastikan form, tabel kriteria, dan tabel hasil tampil. 
Output Langkah 4: halaman muncul dengan gaya minimalis (dominasi putih dan abu-abu, 
sudut melengkung). Tombol belum menghasilkan perhitungan, dan hal ini wajar karena logika 
belum ditambahkan. Jika halaman kosong atau menampilkan teks kode, periksa bahwa berkas 
tersimpan berekstensi .html, bukan .txt. 
Simpan salinan sebagai index_v1.html sebelum melanjutkan. 
Langkah 5 – Prompt 2: Menyisipkan Logika SAW 
Kembali ke percakapan AI yang sama (agar konteks kode sebelumnya tetap dikenali), lalu 
berikan prompt kedua. 
Sekarang, tambahkan logika JavaScript ke dalam kode tadi. Gunakan metode SAW 
(Simple Additive Weighting). Ini kriteria saya: 1. Harga (Cost, Bobot: 30%, satuan juta 
rupiah), 2. RAM (Benefit, Bobot: 40%, satuan GB), 3. Storage (Benefit, Bobot: 30%, 
satuan GB). Gunakan 5 data alternatif laptop berikut: Laptop A (Harga 8, RAM 8, Storage 
256), Laptop B (10, 16, 512), Laptop C (12, 16, 512), Laptop D (7, 8, 512), Laptop E (15, 
32, 1024). Pastikan sistem menampilkan langkah normalisasi matriks sebelum 
menampilkan tabel hasil perankingan. 
Prompt 2 pada langkah ini sengaja tidak memuat aturan algoritma (rumus normalisasi dan 
rumus V), berbeda dari ketentuan empat komponen pada Subbab 4.3. Hal ini disengaja agar 
AI memilih rumus sendiri, sehingga praktikan berlatih mendeteksi dan memperbaiki 
kesalahan, terutama pada kriteria Cost, melalui Langkah 7. Data alternatif dimasukkan 
langsung pada prompt agar hasil aplikasi dapat dibandingkan dengan Langkah 1 tanpa 
perhitungan ulang. Pada Praktik Mandiri, aturan algoritma wajib dinyatakan sejak 
awal.Output Langkah 5: AI memberikan kode baru yang berisi fungsi perhitungan SAW. 
Langkah 6 – Ganti Kode dan Uji Aplikasi 
1. Hapus isi index.html, lalu tempel seluruh kode terbaru dari AI. Simpan.

<!-- page 8 -->
61 
2. Refresh peramban (F5 atau Ctrl + R). 
3. Pastikan kelima alternatif tampil dan tekan tombol hitung. 
4. Pastikan aplikasi menampilkan matriks normalisasi terlebih dahulu, kemudian tabel 
perankingan. 
Output Langkah 6: aplikasi menampilkan matriks normalisasi dan peringkat. Simpan salinan 
sebagai index_v2.html. Tahap berikutnya menentukan apakah hasil tersebut benar. 
Langkah 7 – Validasi dan Debugging (Wajib) 
Bandingkan keluaran aplikasi dengan hasil Langkah 1 menggunakan tabel berikut. 
Pemeriksaan 
Nilai benar (Langkah 1) Nilai pada aplikasi 
Sesuai?
Normalisasi Harga Laptop A 
0,875 
 
 
Normalisasi Harga Laptop E 
0,467 
 
 
Normalisasi RAM Laptop B 
0,5 
 
 
Nilai V Laptop E 
0,8400 
 
 
Peringkat 
E, B, D, C, A 
 
 
 
Gejala kesalahan Cost yang lazim. Jika AI memakai rumus x dibagi maksimum untuk 
Harga, normalisasi Harga Laptop E menjadi 15 / 15 = 1 (bukan 0,467) dan Laptop D menjadi 
7 / 15 = 0,467 (bukan 1). Hasilnya nilai V berubah menjadi sebagai berikut. 
Alternatif 
V (rumus Cost keliru) 
V (benar) 
Laptop A 
0,3350 
0,4375 
Laptop B 
0,5500 
0,5600 
Laptop C 
0,5900 
0,5250 
Laptop D 
0,3900 
0,5500 
Laptop E 
1,0000 
0,8400 
 
Pada kondisi keliru, peringkat menjadi E, C, B, D, A (Laptop C naik ke peringkat 2 dan Laptop 
D turun ke peringkat 4), padahal alternatif yang lebih mahal seharusnya tidak diuntungkan.

<!-- page 9 -->
62 
Jika hasil aplikasi sudah sesuai dengan Langkah 1, tidak diperlukan perbaikan dan praktikan 
melanjutkan ke Langkah 8, tetapi tetap mencatat bahwa validasi telah dilakukan. 
Jika terdapat kesalahan, lakukan debugging tanpa menyentuh kode secara langsung. 
Berikan prompt perbaikan berikut ke AI. 
Terdapat kesalahan perhitungan pada kriteria Harga (Cost). Rumus normalisasi Cost 
pada SAW seharusnya adalah: (Nilai Minimum dari semua alternatif pada kriteria 
tersebut / Nilai Alternatif saat ini). Tolong perbaiki fungsi perhitungan JavaScript-nya 
dan berikan kode yang sudah diperbarui. 
Ganti kode di index.html dengan kode perbaikan, refresh, lalu ulangi pemeriksaan pada tabel 
di atas sampai seluruh baris sesuai. 
Output Langkah 7: seluruh nilai pemeriksaan sesuai dan peringkat aplikasi adalah E, B, D, 
C, A. Simpan salinan sebagai index_v3.html. 
Langkah 8 – Vibe Adjustment: Menyempurnakan Antarmuka 
Setelah logika benar, berikan prompt penyesuaian nuansa berikut. 
Logikanya sudah benar. Sekarang perbaiki interaksinya. Tambahkan transisi yang smooth 
saat tabel hasil muncul. Buat baris alternatif pemenang (Ranking 1) di tabel akhir 
menyala/highlight dengan warna hijau pastel yang elegan. 
Ganti kode dengan versi terbaru, refresh, lalu tekan tombol hitung. Setelah penyesuaian, 
ulangi satu pemeriksaan singkat (nilai V Laptop E = 0,8400 dan peringkat tidak berubah) 
untuk memastikan perubahan visual tidak merusak logika. 
Output Langkah 8: tabel hasil muncul dengan transisi halus, dan baris Laptop E (Ranking 
1) berlatar hijau pastel. 
Langkah 9 – Simpan Hasil Akhir 
1. Simpan kode final pada index.html di folder Praktikum_VibeCoding. 
2. Tangkap layar (screenshot) tampilan matriks normalisasi dan tabel hasil. 
3. Simpan seluruh prompt yang dipakai (Prompt 1, Prompt 2, prompt perbaikan, dan prompt 
penyesuaian) pada satu berkas teks bernama log_prompt.txt. 
4. Pastikan aplikasi berjalan sempurna di peramban setelah dibuka ulang. 
Output Langkah 9: folder berisi index.html final, log_prompt.txt, dan tangkapan layar hasil.

<!-- page 10 -->
63 
6. Praktik Mandiri 
Praktikan membangun aplikasi web SPK dengan metode SAW menggunakan Vibe Coding 
untuk kasus baru berikut, tanpa petunjuk langkah rinci. Seluruh prompt dirancang sendiri 
dengan struktur empat komponen (Subbab 4.3), dikerjakan bertahap (Subbab 4.4), dan seluruh 
hasil aplikasi wajib divalidasi terhadap perhitungan manual yang dikerjakan tanpa AI. Berkas 
yang dibuat: index.html (versi final) dan log_prompt.txt. 
Kasus: Panitia seminar nasional kampus memilih penyedia katering terbaik untuk konsumsi 
peserta. Terdapat 5 pilihan katering (alternatif) yang dinilai dengan 5 kriteria berikut. 
Kriteria
Jenis
Bobot
Keterangan
C1 Harga per porsi
Cost
30 persen
ribu rupiah
C2 Skor rasa
Benefit
25 persen
skor 0 sampai 100 hasil 
uji cicip
C3 Jarak dapur ke 
lokasi acara
Cost
15 persen
kilometer
C4 Kapasitas porsi per 
hari
Benefit
15 persen
porsi
C5 Tingkat keluhan 
pelanggan sebelumnya
Cost
15 persen
skala 1 sampai 5 (5 
paling banyak keluhan)
 
Data katering: 
Alternatif
C1 Harga 
(ribu)
C2 Rasa
C3 Jarak 
(km)
C4 Kapasitas
C5 Keluhan
K1 Katering 
Bunda
32
79
5
700
2
K2 Katering 
Citra
38
91
12
200
2
K3 Katering 
Dapur Nusa
45
90
12
450
1
K4 Katering 
Elok
42
77
9
250
2
K5 Katering 
Fajar
30
84
5
350
1
 
6.1 Perhitungan manual pembanding (tanpa AI). Tentukan jenis kriteria berdasarkan tabel di 
atas dan nilai pembandingnya (minimum atau maksimum), hitung matriks normalisasi R dan 
nilai preferensi V, lalu tentukan peringkat. Catat hasilnya pada tabel berikut. Tabel ini menjadi 
acuan validasi pada 6.4 sampai 6.6. 
Alternatif
R C1
R C2
R C3
R C4
R C5
V
Peringkat
K1
K2
K3
K4
K5
 
6.2 Rancang prompt. Susun dua prompt pada berkas log_prompt.txt sebelum meminta AI 
membuat kode. 
1. Prompt 1 (kerangka UI): memuat komponen peran dan teknologi serta konteks desain. 
Gunakan tema visual yang berbeda dari contoh modul (bukan gaya Apple), misalnya tema 
gelap modern atau tema hijau segar. Minta kerangka UI saja tanpa logika.

<!-- page 11 -->
64 
2. Prompt 2 (logika SAW): memuat keempat komponen, termasuk data kriteria beserta 
jenis dan bobot, data lima katering, dan aturan algoritma (rumus normalisasi Benefit dan 
Cost, rumus V, aturan peringkat). Pada praktik mandiri, aturan algoritma wajib dinyatakan 
sejak awal. 
6.3 Bangun aplikasi bertahap. Terapkan prompt menggunakan AI (boleh ChatGPT, Claude, 
atau AI code editor), simpan versi index_v1.html, index_v2.html, dan seterusnya setiap 
tahap berhasil. Aplikasi akhir wajib memiliki fitur berikut: 
 form input untuk menambah alternatif dan tombol hapus alternatif; 
 pilihan jenis Cost atau Benefit dan kolom bobot untuk setiap kriteria, dengan peringatan 
bila total bobot tidak sama dengan 100 persen; 
 tampilan matriks normalisasi sebelum tabel hasil; 
 tabel hasil berisi nilai V dan peringkat, dengan baris peringkat 1 disorot. 
6.4 Validasi data awal. Masukkan data kasus ke aplikasi, lalu bandingkan dengan hasil 6.1. 
Pemeriksaan
Nilai benar (6.1)
Nilai pada aplikasi
Sesuai?
Normalisasi Harga K1
Normalisasi Jarak K5
Normalisasi Keluhan 
K4
 
 
 
Nilai V K3
Peringkat
 
6.5 Uji kesalahan jenis kriteria melalui aplikasi. Ubah jenis C3 Jarak dari Cost menjadi 
Benefit pada aplikasi, tanpa mengubah data lain. Catat V dan peringkat yang ditampilkan, 
hitung hasil yang sama secara manual untuk memastikan aplikasi konsisten, lalu jelaskan 
mengapa peringkat berubah. Kembalikan C3 menjadi Cost setelah pengujian. 
6.6 Skenario bobot baru. Panitia memutuskan rasa sebagai prioritas utama dengan bobot (15, 
40, 10, 25, 10) persen untuk C1 sampai C5. Masukkan bobot baru ke aplikasi, catat V dan 
peringkat, lalu verifikasi dengan perhitungan manual. Tuliskan apakah katering terbaik berubah 
dan mengapa. 
6.7 Debugging melalui prompt. Jika pada 6.4 sampai 6.6 ditemukan nilai yang tidak sesuai, 
tuliskan prompt perbaikan yang memuat tiga unsur (lokasi masalah, rumus yang benar, 
permintaan keluaran kode lengkap), terapkan, lalu ulangi validasi. Jika aplikasi sudah benar 
sejak awal, tuliskan satu prompt perbaikan hipotetis untuk kemungkinan kesalahan normalisasi 
kriteria Cost pada kriteria Keluhan, disertai alasan mengapa kriteria tersebut rawan salah. 
6.8 Vibe adjustment. Berikan dua prompt penyesuaian antarmuka yang berbeda dari contoh 
modul (misalnya mode terang dan gelap, pengurutan tabel, atau tampilan responsif di layar 
ponsel). Setelah itu ulangi satu pemeriksaan V (misalnya V K3) untuk memastikan perubahan 
visual tidak merusak logika. 
6.9 Dokumentasi dan refleksi. Lengkapi log_prompt.txt dengan seluruh prompt beserta 
ringkasan hasil setiap prompt. Tuliskan refleksi singkat (maksimal satu halaman) yang 
menjawab: (1) kesalahan apa yang dibuat AI, bila ada, (2) bagaimana kesalahan itu dikenali, (3) 
bagian prompt mana yang paling menentukan akurasi, dan (4) apa yang akan diubah pada 
prompt bila dikerjakan ulang. 
Hasil yang dikumpulkan: (1) lembar perhitungan 6.1 pada excel, (2) berkas index.html 
final beserta versi tahapan (index_v1.html dan seterusnya), (3) log_prompt.txt, (4)

<!-- page 12 -->
65 
tangkapan layar matriks normalisasi dan tabel hasil pada kondisi awal serta pada skenario 6.5 
dan 6.6, (5) tabel validasi 6.4, dan (6) refleksi 6.9.
