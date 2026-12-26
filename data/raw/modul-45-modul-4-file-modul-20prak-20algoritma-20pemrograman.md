---
source: moodle-prac.labsi.web.id/course-45/modul-4-file-Modul_20Prak_20Algoritma_20Pemrograman.pdf
type: modul
course_id: 45
title: modul-4-file-Modul_20Prak_20Algoritma_20Pemrograman
pages: 13
---

# modul-4-file-Modul_20Prak_20Algoritma_20Pemrograman

<!-- page 1 -->
30

<!-- page 2 -->
31 
 
Modul Praktikum 4: Modularisasi Kode: Pendekatan 
Terstruktur dalam Pengembangan Program 
Deskripsi Pertemuan 
 
Praktikum ini dirancang untuk membantu mahasiswa memahami dan 
menerapkan prinsip modularitas dalam pemrograman sebagai strategi untuk 
mengelola kompleksitas program. Modularitas adalah pendekatan pemrograman 
yang membagi program besar menjadi bagian-bagian kecil yang mandiri (modul), 
sehingga kode lebih mudah dibaca, dipelihara, dan diuji. Dalam praktikum ini, 
mahasiswa akan mempelajari cara merancang program dengan struktur modular, 
membedakan antara fungsi utama dan subrutin, serta membangun program 
dengan membagi tugas ke dalam fungsi-fungsi terpisah. Mahasiswa juga akan 
mengembangkan kemampuan berpikir logis dan terstruktur dalam merancang 
solusi pemrograman yang efisien. Melalui latihan langsung dan studi kasus 
sederhana, praktikum ini mendorong mahasiswa untuk membiasakan diri dengan 
praktik pemrograman yang baik dan profesional. Praktikum ini menjadi fondasi 
penting sebelum mahasiswa mempelajari konsep lanjutan seperti pemrograman 
berorientasi objek atau pengembangan perangkat lunak skala besar. 
Syarat Kompetensi 
Mahasiswa diharapkan memiliki pemahaman tentang: 
1. Mahasiswa mampu menerapkan konsep matematika secara tepat dalam 
pemrograman, termasuk penggunaan ekspresi, tipe data abstrak, relasi 
rekursif, serta melakukan penalaran formal terhadap efisiensi dan 
kebenaran algoritma. 
2. Mahasiswa mampu melakukan evaluasi efisiensi algoritma secara empiris 
melalui pengujian performa berbasis implementasi program. 
Standar Kompetensi 
Setelah menyelesaikan praktikum, mahasiswa diharapkan mampu mencapai 
kompetensi minimal sebagai berikut: 
1. Mahasiswa mampu memahami dan menjelaskan konsep dasar aljabar 
fungsi dalam matematika. 
2. Mahasiswa mampu menerapkan prinsip modularitas dalam pemrograman 
untuk mengelola kompleksitas program. 
3. Mahasiswa mampu mendefinisikan subrutin/metode/fungsi dalam 
program.

<!-- page 3 -->
32 
 
4. Mahasiswa mampu mendefinisikan subrutin/metode/fungsi dengan 
parameter sebagai argumen. 
5. Mahasiswa mampu menentukan dan mengembalikan nilai dari suatu 
subrutin/metode/fungsi. 
6. Mahasiswa mampu menggunakan (memanggil) subrutin/metode/fungsi 
dari bagian lain dalam kode program. 
 
Dasar Teori 
1. Aljabar Fungsi dalam Matematika 
 
Dalam matematika, fungsi adalah suatu relasi yang menghubungkan setiap 
elemen dari himpunan domain (input) dengan tepat satu elemen di himpunan 
kodomain (output). Notasi umum untuk fungsi adalah: 
 
f(x) = suatu aturan atau operasi terhadap x  
Fungsi dapat digunakan untuk memodelkan berbagai hubungan dalam kehidupan 
nyata dan juga menjadi dasar dalam pemrograman komputer. Konsep aljabar 
fungsi meliputi operasi seperti penjumlahan, pengurangan, perkalian, pembagian, 
dan komposisi antar fungsi. 
Contoh Fungsi Sederhana (dalam matematika): 
Misal: 
f(x)=2x+3 
g(x)=x2 
 
Maka: 
f(2)=2(2)+3=7 
g(3)=32=9 
 
Contoh dalam Kode Python: 
 
def f(x): 
    return 2 * x + 3

<!-- page 4 -->
33 
 
def g(x): 
    return x ** 2 
 
# Contoh pemanggilan fungsi 
print(f(2))  # Output: 7 
print(g(3))  # Output: 9 
 
 
Contoh ini memperlihatkan bagaimana konsep aljabar fungsi diterapkan dalam 
bentuk pemrograman menggunakan fungsi sederhana. 
 
2. Prinsip Modularitas dalam Pemrograman 
Modularitas adalah prinsip dalam pemrograman yang membagi program 
menjadi bagian-bagian kecil (modul) yang mandiri dan memiliki fungsi spesifik. 
Setiap modul dirancang agar mudah dipahami, diuji, dipelihara, dan digunakan 
kembali. 
Modularitas 
membantu 
mengurangi 
kompleksitas 
program, 
meningkatkan 
keterbacaan 
kode, 
dan 
memudahkan 
kolaborasi 
dalam 
pengembangan perangkat lunak. 
Modul dapat berupa fungsi, prosedur, kelas, atau file terpisah yang saling 
bekerja sama. 
Contoh Modularitas (Python): 
 
def input_data(): 
    name = input("Masukkan nama: ") 
    return name 
 
def proses_data(name): 
    return name.upper() 
 
def tampilkan_hasil(name): 
    print("Nama dalam huruf kapital:", name) 
 
# Program utama 
nama = input_data() 
nama_kapital = proses_data(nama) 
tampilkan_hasil(nama_kapital) 
 
Contoh di atas membagi program menjadi tiga fungsi terpisah sesuai tugasnya, 
sehingga kode lebih terstruktur dan mudah dikelola.

<!-- page 5 -->
34 
 
. 
3. Definisi Subrutin/Metode/Fungsi dalam Program 
Fungsi (juga disebut subrutin atau metode, tergantung konteks bahasa 
pemrograman) adalah blok kode terpisah yang dirancang untuk menjalankan tugas 
tertentu. Fungsi dapat dipanggil kapan saja selama program berjalan, dan dapat 
digunakan berulang kali untuk menghindari penulisan kode yang sama berulang-
ulang. 
Fungsi biasanya terdiri dari: 
a. Nama fungsi 
b. Parameter (opsional) 
c. Blok perintah 
d. Nilai balik (opsional) 
Contoh Fungsi Sederhana (Python): 
 
def sapa(): 
    print("Halo, selamat datang!") 
 
# Pemanggilan fungsi 
sapa() 
 
Contoh di atas menunjukkan definisi fungsi sapa() yang tidak memiliki parameter 
dan tidak mengembalikan nilai. Fungsi ini hanya mencetak pesan ke layar. Ini 
adalah langkah dasar dalam membuat program yang lebih modular dan 
terstruktur. 
 
4. Fungsi dengan Parameter sebagai Argumen: 
Fungsi dengan parameter memungkinkan kita untuk mengirimkan data 
dari luar ke dalam fungsi agar dapat diproses. Parameter adalah variabel yang 
ditentukan saat fungsi didefinisikan, sedangkan argumen adalah nilai nyata yang 
dikirim saat fungsi dipanggil. 
Penggunaan parameter membuat fungsi menjadi lebih fleksibel dan dapat 
digunakan untuk berbagai input tanpa menulis ulang kode. 
Contoh Fungsi dengan Parameter (Python): 
 
def sapa(nama):

<!-- page 6 -->
35 
 
    print(f"Halo, {nama}!") 
 
# Pemanggilan fungsi dengan argumen 
sapa("Andi") 
sapa("Budi") 
 
 
Pada contoh di atas, fungsi sapa(nama) memiliki satu parameter nama. Saat fungsi 
dipanggil, kita memberikan argumen seperti "Andi" atau "Budi", sehingga hasilnya 
bisa disesuaikan dengan input tersebut. Ini merupakan dasar penting dalam 
membuat fungsi yang dinamis. 
 
5. Mengembalikan Nilai dari Fungsi: 
Fungsi tidak hanya digunakan untuk menjalankan perintah, tetapi juga 
dapat mengembalikan nilai (return value) ke bagian pemanggilnya. Nilai yang 
dikembalikan bisa berupa angka, string, boolean, list, atau tipe data lainnya, 
tergantung kebutuhan program. 
Untuk mengembalikan nilai, digunakan perintah return di dalam fungsi. 
Nilai ini kemudian dapat disimpan dalam variabel atau digunakan langsung dalam 
ekspresi lain.. 
Contoh Fungsi yang Mengembalikan Nilai (Python): 
 
def tambah(a, b): 
    return a + b 
 
# Menyimpan nilai hasil fungsi 
hasil = tambah(3, 5) 
print("Hasil penjumlahan:", hasil) 
 
Pada contoh di atas, fungsi tambah(a, b) mengembalikan hasil penjumlahan dua 
angka menggunakan return. Nilai tersebut bisa digunakan kembali di luar fungsi, 
misalnya untuk ditampilkan atau diproses lebih lanjut. 
 
6. Pemanggilan Fungsi dari Bagian Lain Program: 
Setelah sebuah fungsi didefinisikan, fungsi tersebut dapat dipanggil 
(digunakan) dari bagian lain dalam program, seperti dari fungsi utama (main) atau

<!-- page 7 -->
36 
 
dari fungsi lainnya. Pemanggilan fungsi memungkinkan program berjalan secara 
terstruktur dan memisahkan logika ke dalam bagian-bagian yang lebih kecil. 
Pemanggilan dilakukan dengan menuliskan nama fungsi diikuti tanda 
kurung, dan jika ada parameter, disertakan nilai argumennya.. 
Contoh Pemanggilan Fungsi (Python): 
 
def hitung_luas_persegi(sisi): 
    return sisi * sisi 
 
def tampilkan_hasil(): 
    luas = hitung_luas_persegi(4) 
    print("Luas persegi:", luas) 
 
# Program utama 
tampilkan_hasil() 
 
Pada contoh di atas, fungsi hitung_luas_persegi dipanggil dari dalam fungsi 
tampilkan_hasil, lalu tampilkan_hasil dipanggil dari bagian utama program. Ini 
menunjukkan bagaimana fungsi saling berinteraksi untuk menyelesaikan tugas 
secara modular. 
 
Praktikum Tertuntun: Program Deret Bilangan Berpola dengan 
Fungsi Modular 
Langkah-Langkah Algoritma 
1. Memahami Aturan Pola Deret: 
Pertama, dianalisis aturan-aturan deret bilangan berdasarkan soal: 
a. Baris pertama dimulai dari x dan dicetak sebanyak n angka. 
b. Baris berikutnya menyesuaikan jumlah bilangan (n) berdasarkan 
nilai c. 
c. Nilai x akan berubah tergantung ganjil-genapnya baris, serta dibatasi 
antara 0–9. 
2. Menentukan Komponen Utama Program: 
Dibutuhkan minimal tiga fungsi: 
a. Fungsi/prosedur untuk mencetak baris. 
b. Fungsi dengan parameter untuk menjalankan logika program.

<!-- page 8 -->
37 
 
c. Fungsi dengan nilai kembalian untuk mengatur batas nilai x. 
 
3. Membuat Fungsi update_x_naik(x): 
a. Fungsi 
ini 
bertugas 
menambahkan 
x 
dengan 
1, 
dan 
mengembalikannya. 
b. Jika x > 9, akan dikembalikan ke 0 (sesuai aturan g).. 
4. Membuat Fungsi cetak_baris(x, n): 
a. Fungsi ini mencetak n angka mulai dari x. 
b. Di dalamnya, x di-update secara berurutan menggunakan 
update_x_naik. 
c. Mengembalikan nilai x terakhir yang telah dicetak.. ).. 
5. Membuat Fungsi Utama deret_bilangan(x, y, n, c): 
 
Fungsi ini menjalankan seluruh logika untuk mencetak y baris. 
Untuk setiap baris: 
 
a. Cetak baris menggunakan cetak_baris. 
b. Periksa apakah baris ganjil atau genap: 
Jika ganjil: x += 1 dan c = -c 
Jika genap: x -= 2 dan c = -c 
c. Setelah perubahan x, disesuaikan kembali agar tetap dalam rentang 
0–9. 
d. Update nilai n dengan n + c. 
6. Menyiapkan Blok Utama Program: 
a. Deklarasi awal nilai-nilai variabel (x, y, n, dan c). 
b. Pemanggilan fungsi deret_bilangan() sebagai titik masuk program. 
7. Menambahkan Komentar: 
 
Setiap bagian penting diberi komentar untuk memudahkan 
pemahaman program. 
 
Berikut ini adalah kode Python lengkap sesuai dengan aturan yang kamu berikan, 
dilengkapi dengan 3 fungsi berbeda dan komentar untuk menjelaskan setiap 
bagian:

<!-- page 9 -->
38 
 
# Fungsi untuk mencetak satu baris bilangan sebanyak n elemen 
def cetak_baris(x, n): 
    for _ in range(n): 
        print(x, end=' ') 
        x = update_x_naik(x) 
    print() 
    return x  # mengembalikan nilai x terakhir 
 
# Fungsi dengan nilai kembalian untuk update nilai x (bertambah 1, lalu cek 
overflow 9) 
def update_x_naik(x): 
    x += 1 
    if x > 9: 
        x = 0 
    return x 
 
# Fungsi utama untuk menjalankan logika program 
def deret_bilangan(x_awal, jumlah_baris, n_awal, c_awal): 
    x = x_awal 
    n = n_awal 
    c = c_awal 
 
    for baris in range(1, jumlah_baris + 1): 
        # Cetak baris dan update x berdasarkan elemen terakhir yang dicetak 
        x = cetak_baris(x, n) 
 
        # Periksa apakah baris ganjil atau genap dan update x serta c 
        if baris % 2 == 1:  # Baris ganjil 
            x += 1 
            c = -c 
        else:  # Baris genap 
            x -= 2 
            c = -c 
 
        # Penyesuaian x jika melebihi batas 0-9 
        if x > 9: 
            x = 0 
        elif x < 0: 
            x = 9 
 
        # Update nilai n untuk baris berikutnya 
        n = n + c

<!-- page 10 -->
39 
 
# ===================== 
# Program utama 
# ===================== 
 
# Deklarasi awal 
x = 7      # nilai awal 
y = 10     # jumlah baris 
n = 7      # jumlah elemen pada baris pertama 
c = 2      # perubahan jumlah elemen tiap baris 
 
# Panggil fungsi utama 
deret_bilangan(x, y, n, c) 
 
 
Penjelasan Fungsi: 
1. cetak_baris(x, n) adalah fungsi prosedural yang mencetak n angka mulai dari x, 
dan mengembalikan nilai x terakhir setelah dicetak. 
2. update_x_naik(x) adalah fungsi dengan nilai kembalian untuk menambah x dan 
mengatur agar tetap dalam batas 0–9. 
3. deret_bilangan(x, y, n, c) adalah fungsi dengan parameter utama yang 
menjalankan seluruh logika sesuai aturan. 
 
 
Praktikum Mandiri: Fungsi Evaluasi REGEX 
Langkah-Langkah Algoritma 
1. Inisialisasi REGEX: 
a. REX: \b\w{6,}\b 
b. REX: \bprogram\b 
c. REX: \b(?=\w*a)(?=\w*i)\w+\b 
3. Struktur Fungsi 
a. Fungsi prosedural untuk mencetak hasil akhir. 
b. Fungsi dengan parameter untuk menerima input teks dan 
melakukan evaluasi. 
c. Fungsi dengan nilai kembalian untuk menghitung jumlah hasil regex 
tertentu.

<!-- page 11 -->
40 
 
Kode Python Lengkap: 
 
import re 
 
# Fungsi dengan nilai kembalian: menghitung jumlah kata > 5 karakter 
def hitung_kata_panjang(teks): 
    pola = r'\b\w{6,}\b' 
    hasil = re.findall(pola, teks) 
    return len(hasil) 
 
# Fungsi dengan nilai kembalian: menghitung jumlah kemunculan kata 
'program' (kata atau bagian kalimat) 
def hitung_kata_program(teks): 
    pola = r'\bprogram\b' 
    hasil = re.findall(pola, teks, re.IGNORECASE) 
    return len(hasil) 
 
# Fungsi dengan nilai kembalian: menghitung kata yang mengandung huruf 
'a' dan 'i' 
def hitung_kata_ai(teks): 
    kata_kata = re.findall(r'\b\w+\b', teks) 
    hasil = [kata for kata in kata_kata if 'a' in kata.lower() and 'i' in 
kata.lower()] 
    return len(hasil) 
 
# Fungsi dengan parameter: mengatur proses evaluasi 
def evaluasi_regex(teks): 
    panjang = hitung_kata_panjang(teks) 
    program = hitung_kata_program(teks) 
    vokal_ai = hitung_kata_ai(teks) 
    tampilkan_hasil(panjang, program, vokal_ai) 
 
# Fungsi prosedural: menampilkan hasil akhir 
def tampilkan_hasil(panjang, program, vokal_ai): 
    print("Jumlah kata dengan panjang > 5 karakter :", panjang) 
    print("Jumlah kata 'program'                  :", program) 
    print("Jumlah kata mengandung huruf 'a' dan 'i':", vokal_ai) 
 
# ======================= 
# Program Utama 
# ======================= 
input_teks = input("Masukkan paragraf atau kalimat:\n") 
evaluasi_regex(input_teks)

<!-- page 12 -->
41 
 
 
 
Pertanyaan Evaluasi Pemahaman dan Skill Mahasiswa 
1. Jelaskan perbedaan antara fungsi dengan nilai kembalian dan prosedur 
(fungsi tanpa return) dalam konteks program regex. Berikan contoh singkat 
masing-masing. 
2. Tulislah sebuah fungsi Python bernama temukan_email(teks) yang 
menggunakan regex untuk menemukan semua alamat email dalam sebuah 
paragraf, dan kembalikan hasilnya sebagai list. 
3. Modifikasi fungsi berikut agar menerima parameter regex dari luar (tidak 
hardcoded) dan mencetak jumlah kecocokan dalam string input: 
 
def hitung_kecocokan(teks): 
    hasil = re.findall(r'\bprogram\b', teks) 
    print(len(hasil)) 
 
 
4. Buatlah fungsi jumlah_kata_vokal(teks) yang menggunakan Regex untuk 
menghitung jumlah kata yang mengandung minimal dua huruf vokal 
berbeda (contoh: 'ai', 'ou', dll). Gunakan kombinasi fungsi dan regex. 
 
5. Diberikan kode berikut, jelaskan apa yang dilakukan setiap baris dan 
bagaimana alur pemanggilan fungsi bekerja: 
 
 
def regex_panjang_kata(teks): 
    return len(re.findall(r'\b\w{6,}\b', teks)) 
 
def cetak_hasil(teks): 
    jumlah = regex_panjang_kata(teks) 
    print("Jumlah kata > 5 karakter:", jumlah) 
 
paragraf = "Regex sangat berguna dalam pencarian dan 
pemrosesan teks secara efisien." 
cetak_hasil(paragraf) 
 
 
Tugas Laporan Praktikum 
1. Deret Bilangan Pola Dinamis

<!-- page 13 -->
42 
 
Deskripsi Soal: 
Buatlah sebuah program Python yang mencetak deretan bilangan 
berdasarkan aturan berikut: 
1. Baris pertama dimulai dari angka x (misalnya x = 5) 
2. Jumlah baris y ditentukan pengguna (input) 
3. Setiap baris berisi n angka, dan n bertambah atau berkurang 
sebesar c di setiap baris 
4. Jika baris ganjil: x = x + 1, c = -c 
5. Jika baris genap: x = x - 2, c = -c 
6. Nilai x dibatasi 0–9, jika lebih besar dari 9 maka x = 0, jika kurang dari 
0 maka x = 9. 
 
Ketentuan: 
Gunakan minimal 3 fungsi: 
1. Fungsi untuk mencetak satu baris angka 
2. Fungsi dengan parameter untuk mengatur alur cetak 
3. Fungsi dengan return value untuk memperbarui nilai x 
Tambahkan komentar untuk menjelaskan setiap fungsi 
 
Output yang Diharapkan: 
Deret bilangan tercetak per baris sesuai pola dan logika program.
