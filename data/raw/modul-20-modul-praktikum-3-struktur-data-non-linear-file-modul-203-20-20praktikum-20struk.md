---
source: moodle-prac.labsi.web.id/course-20/modul-praktikum-3-struktur-data-non-linear-file-Modul_203_20-_20Praktikum_20Struktur_20Data_202025.pdf
type: modul
course_id: 20
title: modul-praktikum-3-struktur-data-non-linear-file-Modul_203_20-_20Praktikum_20Struktur_20Data_202025
pages: 10
---

# modul-praktikum-3-struktur-data-non-linear-file-Modul_203_20-_20Praktikum_20Struktur_20Data_202025

<!-- page 1 -->
1

<!-- page 2 -->
1 
 
 
 
Modul Praktikum 3 : Struktur Data Non-
Linear 
Deskripsi Pertemuan 
Pada pertemuan ini, mahasiswa akan mempelajari dan mengimplementasikan dua jenis 
struktur data non-linear, yaitu dictionary dan binary search tree (BST). Pertemuan ini 
dibagi menjadi dua bagian utama: 
Studi Kasus 1: Menghitung Frekuensi Kemunculan Kata Menggunakan Dictionary 
Mahasiswa akan membuat program untuk menghitung frekuensi kemunculan kata dalam 
sebuah teks. Struktur data dictionary akan digunakan untuk menyimpan kata sebagai 
kunci dan frekuensi kemunculannya sebagai nilai. Untuk penyimpanan data hasil 
frekuensi kata, mahasiswa akan menggunakan file berformat JSON, yang mempermudah 
proses serialisasi dan deserialisasi data. Mahasiswa juga akan mempelajari bagaimana 
konsep hashing diterapkan dalam dictionary untuk penyimpanan dan akses data yang 
efisien. 
Studi Kasus 2: Implementasi Binary Search Tree untuk Data Mahasiswa Pada bagian 
kedua, mahasiswa akan mengimplementasikan struktur data binary search tree (BST) 
untuk menyimpan data mahasiswa, yang terdiri dari NIM, nama, dan jurusan. Mahasiswa 
diharuskan untuk menerapkan operasi dasar pada BST, yaitu pencarian, penambahan, 
dan penghapusan node. Selain itu, penyimpanan data mahasiswa dilakukan 
menggunakan struktur XML secara mandiri, memberikan pengalaman langsung dalam 
mengolah data dengan format berbasis markup.

<!-- page 3 -->
2 
 
Syarat Kompetensi 
Memahami konsep dasar struktur data non-linear, terutama dictionary dan tree. 
Standar Kompetensi 
1. Mampu menggunakan dictionary untuk menyimpan dan mengakses data dengan 
kunci unik. 
2. Mampu mengimplementasikan binary search tree dan melakukan operasi pencarian, 
penambahan, dan penghapusan node. 
3. Mampu menjelaskan konsep hashing dan penerapannya dalam dictionary. 
Dasar Teori 
Struktur data merupakan cara untuk menyimpan dan mengorganisasi data sehingga 
dapat digunakan secara efisien. Dalam dunia pemrograman, pemahaman tentang 
struktur data sangat penting untuk mendukung pengelolaan data yang optimal. Modul ini 
akan fokus pada dua jenis struktur data non-linear, yaitu dictionary dan binary search tree 
(BST), yang memiliki peran signifikan dalam pemrosesan data kompleks. 
Dictionary 
Dictionary atau kamus adalah struktur data yang menyimpan pasangan kunci-nilai (key-
value pairs), di mana setiap kunci unik digunakan untuk mengakses nilai yang terkait. 
Konsep ini sangat efisien dalam hal pencarian, penyisipan, dan penghapusan data. Setiap 
kunci dipetakan melalui mekanisme hashing, yang memungkinkan akses langsung ke data 
tanpa perlu mencari secara sekuensial. 
1. Hashing: Hashing adalah teknik yang digunakan dalam dictionary untuk memetakan 
kunci menjadi indeks yang unik di dalam tabel. Teknik ini memastikan bahwa 
pencarian data dapat dilakukan dengan cepat, meskipun jumlah data besar. Namun, 
tantangan dalam hashing adalah menangani collisions, yaitu ketika dua kunci yang 
berbeda menghasilkan nilai hash yang sama. 
2. Implementasi dalam Studi Kasus: Pada studi kasus pertama, dictionary digunakan 
untuk menghitung frekuensi kemunculan kata dalam teks. Setiap kata dalam teks 
akan disimpan sebagai kunci, dan frekuensi kemunculannya sebagai nilai. Selain itu, 
data hasil perhitungan frekuensi akan disimpan dalam file JSON, yang menyediakan 
cara yang efisien dan terstruktur untuk menyimpan data berbasis dictionary. 
Keterkaitan dengan Kompetensi: 
1. Mahasiswa diharapkan memahami bagaimana dictionary bekerja secara konseptual 
dan praktis, serta dapat mengimplementasikan program yang memanfaatkan 
dictionary untuk menyimpan dan mengakses data dengan kunci unik. 
2. Mahasiswa juga harus mampu menjelaskan bagaimana konsep hashing berperan 
dalam optimalisasi penyimpanan data di dictionary.

<!-- page 4 -->
3 
 
Binary Search Tree (BST) 
Binary Search Tree (BST) adalah struktur data berbentuk pohon (tree) di mana setiap node 
memiliki paling banyak dua child nodes, yaitu left dan right. Pada BST, nilai node di 
sebelah kiri lebih kecil daripada nilai node induknya, dan nilai di sebelah kanan lebih 
besar. Struktur ini memungkinkan pencarian, penyisipan, dan penghapusan data 
dilakukan dengan kompleksitas waktu yang relatif efisien. 
1. Operasi pada BST: Beberapa operasi dasar pada BST meliputi: 
a. Pencarian (Search): Operasi ini dilakukan dengan memulai dari akar (root), 
dan membandingkan nilai yang dicari dengan nilai pada node. Jika nilai lebih 
kecil, pencarian akan dilanjutkan ke anak kiri, dan sebaliknya untuk anak 
kanan. 
b. Penyisipan (Insertion): Proses menambahkan node baru dilakukan dengan 
mengikuti aturan BST, yaitu membandingkan nilai baru dengan node yang ada 
dan menempatkannya di posisi yang tepat. 
c. Penghapusan (Deletion): Penghapusan node dalam BST dapat menjadi 
kompleks karena ada beberapa kondisi, seperti node tanpa anak, node dengan 
satu anak, atau node dengan dua anak. 
2. Implementasi dalam Studi Kasus: Dalam studi kasus kedua, mahasiswa akan 
mengimplementasikan BST untuk menyimpan data mahasiswa (NIM, nama, jurusan). 
Mahasiswa diwajibkan untuk mengelola penyimpanan data tersebut secara mandiri 
menggunakan XML, yang memungkinkan struktur data dapat disimpan dalam format 
terstruktur yang mudah diakses dan diolah kembali. 
Keterkaitan dengan Kompetensi: 
a. Mahasiswa harus mampu mengimplementasikan dan memodifikasi BST untuk 
berbagai operasi seperti pencarian, penambahan, dan penghapusan node. 
b. Kompetensi ini juga mencakup kemampuan mahasiswa untuk memahami 
konsep dasar tree dan bagaimana mengaplikasikannya dalam situasi nyata, 
seperti menyimpan data mahasiswa secara efisien. 
JSON dan XML sebagai Media Penyimpanan Data 
1. JSON (JavaScript Object Notation): JSON adalah format penyimpanan data yang 
ringan dan mudah dibaca oleh manusia maupun mesin. JSON sering digunakan untuk 
mengirim dan menerima data dari server karena strukturnya yang sederhana. Pada 
studi kasus pertama, mahasiswa akan menggunakan JSON untuk menyimpan hasil 
frekuensi kata, memberikan pengalaman langsung dalam menyimpan data berbasis 
objek. 
2. XML (Extensible Markup Language): XML adalah format markup yang dirancang 
untuk menyimpan dan mentransmisikan data dalam bentuk yang terstruktur. XML 
sering digunakan dalam aplikasi yang membutuhkan pertukaran data antara sistem

<!-- page 5 -->
4 
 
yang berbeda. Pada studi kasus kedua, mahasiswa akan menyimpan struktur BST 
yang berisi data mahasiswa dalam format XML, memberikan pengalaman tentang 
bagaimana menyimpan data dalam format yang terstruktur dan dapat diakses 
kembali. 
Praktikum Tertuntun : Menghitung Frekuensi Kata dalam Teks 
Menggunakan Dictionary dan JSON 
Tahap Persiapan 
1. Pastikan Anda sudah memahami dasar teori tentang struktur data dictionary dan 
konsep dasar JSON. 
2. Siapkan perangkat lunak pemrograman Python versi terbaru (minimal Python 3.x) 
yang sudah terinstall di komputer Anda. 
3. Pastikan Anda memiliki text editor atau IDE (Integrated Development Environment) 
seperti VS Code atau PyCharm. 
4. Siapkan sebuah file teks yang berisi kalimat atau paragraf yang akan dianalisis untuk 
menghitung frekuensi kemunculan kata. 
Langkah-Langkah Algoritma 
1. Baca isi teks dari file teks eksternal. 
2. Pisahkan teks menjadi daftar kata. 
3. Buat sebuah dictionary untuk menyimpan kata-kata sebagai kunci, dan frekuensi 
kemunculannya sebagai nilai. 
4. Untuk setiap kata dalam daftar, periksa apakah kata tersebut sudah ada dalam 
dictionary: 
a. Jika sudah ada, tingkatkan nilai frekuensi (nilai dari kunci tersebut) sebesar 1. 
b. Jika belum ada, tambahkan kata tersebut sebagai kunci dengan nilai frekuensi 1. 
5. Simpan hasil dictionary dalam format JSON ke file eksternal. 
6. Tampilkan hasil frekuensi kemunculan kata. 
Decomposisi Kasus 1 Menjadi Unit Fungsi dan Variabel 
Menggunakan pendekatan structural programming, kasus ini dapat dipecah menjadi 
beberapa unit fungsi: 
1. Fungsi Utama: 
a. baca_file(file_path): Membaca teks dari file. 
b. hitung_frekuensi(teks): 
Menghitung 
frekuensi 
kemunculan 
kata 
menggunakan dictionary. 
c. simpan_json(data, file_path): Menyimpan hasil frekuensi ke file JSON. 
2. Variabel Utama:

<!-- page 6 -->
5 
 
a. file_path: Lokasi file teks input. 
b. teks: Teks yang akan dianalisis. 
c. frekuensi: Sebuah dictionary yang menyimpan kata dan frekuensinya. 
d. json_file: Lokasi file JSON untuk menyimpan hasil. 
Struktur Directory dan File 
Struktur direktori untuk proyek ini: 
modul_praktikum_3/ 
│ 
├── main.py              # Program utama 
├── input_teks.txt       # File teks yang akan dianalisis 
├── hasil_frekuensi.json # Hasil dalam format JSON 
└── README.md            # Penjelasan singkat proyek 
 
Rancangan Struktur JSON 
Hasil dictionary akan disimpan dalam format JSON dengan struktur sebagai berikut: 
{ 
  "kata1": frekuensi1, 
  "kata2": frekuensi2, 
  ... 
} 
 
 Contoh hasil: 
{ 
  "python": 3, 
  "program": 1, 
  "adalah": 2 
} 
  
 Implementasi Tiap Unit dengan Bahasa Python 
1. Fungsi Membaca File Teks 
def baca_file(file_path): 
    with open(file_path, 'r') as file: 
        teks = file.read() 
    return teks 
  
2. Fungsi Menghitung Frekuensi Kata 
def hitung_frekuensi(teks): 
    frekuensi = {} 
    kata_kata = teks.split()  # Memisahkan teks berdasarkan spasi 
    for kata in kata_kata: 
        kata = kata.lower()  # Mengubah semua kata menjadi huruf kecil 
        if kata in frekuensi: 
            frekuensi[kata] += 1 
        else: 
            frekuensi[kata] = 1 
    return frekuensi

<!-- page 7 -->
6 
 
  
3. Fungsi Menyimpan Hasil ke File JSON 
import json 
  
def simpan_json(data, file_path): 
    with open(file_path, 'w') as json_file: 
        json.dump(data, json_file, indent=4) 
  
  
Integrasi Program 
Pada tahap ini, unit-unit fungsi akan digabungkan menjadi satu kesatuan program yang 
utuh. 
def main(): 
    # Tahap persiapan 
    input_file = 'input_teks.txt' 
    output_file = 'hasil_frekuensi.json' 
  
    # Membaca file teks 
    teks = baca_file(input_file) 
  
    # Menghitung frekuensi kata 
    frekuensi_kata = hitung_frekuensi(teks) 
  
    # Menyimpan hasil ke file JSON 
    simpan_json(frekuensi_kata, output_file) 
  
    # Menampilkan hasil 
    print(f"Frekuensi kata berhasil disimpan di {output_file}") 
  
if __name__ == '__main__': 
    main() 
  
  
Code Program Lengkap 
import json 
  
# Fungsi untuk membaca teks dari file 
def baca_file(file_path): 
    with open(file_path, 'r') as file: 
        teks = file.read() 
    return teks 
  
# Fungsi untuk menghitung frekuensi kemunculan kata 
def hitung_frekuensi(teks): 
    frekuensi = {} 
    kata_kata = teks.split()  # Memisahkan teks menjadi kata-kata 
    for kata in kata_kata: 
        kata = kata.lower()  # Mengubah kata menjadi huruf kecil 
        if kata in frekuensi: 
            frekuensi[kata] += 1 
        else: 
            frekuensi[kata] = 1 
    return frekuensi 
  
# Fungsi untuk menyimpan hasil ke file JSON

<!-- page 8 -->
7 
 
def simpan_json(data, file_path): 
    with open(file_path, 'w') as json_file: 
        json.dump(data, json_file, indent=4) 
  
# Fungsi utama untuk mengintegrasikan seluruh unit program 
def main(): 
    # Tahap persiapan: file input dan output 
    input_file = 'input_teks.txt' 
    output_file = 'hasil_frekuensi.json' 
  
    # Membaca teks dari file 
    teks = baca_file(input_file) 
  
    # Menghitung frekuensi kemunculan kata 
    frekuensi_kata = hitung_frekuensi(teks) 
  
    # Menyimpan hasil ke file JSON 
    simpan_json(frekuensi_kata, output_file) 
  
    # Menampilkan hasil 
    print(f"Frekuensi kata berhasil disimpan di {output_file}") 
  
# Jalankan program 
if __name__ == '__main__': 
    main() 
  
Praktikum Mandiri : Implementasi Binary Search Tree untuk Menyimpan 
Data Mahasiswa dan Penyimpanan dalam XML 
Langkah-Langkah Algoritma 
1. Buat sebuah struktur data binary search tree (BST) untuk menyimpan data 
mahasiswa, di mana setiap mahasiswa memiliki atribut: NIM (sebagai kunci), nama, 
dan jurusan. 
2. Untuk setiap data mahasiswa: 
a. Jika BST masih kosong, tambahkan data mahasiswa sebagai node akar. 
b. Jika tidak kosong, bandingkan NIM mahasiswa dengan NIM pada node saat ini: 
1) Jika NIM lebih kecil, tambahkan ke subtree kiri. 
2) Jika NIM lebih besar, tambahkan ke subtree kanan. 
3. Implementasikan operasi dasar pada BST: 
a. Pencarian (Search): Cari mahasiswa berdasarkan NIM dengan menelusuri pohon. 
b. Penyisipan (Insert): Tambahkan mahasiswa baru ke dalam BST dengan 
mempertahankan sifat-sifat BST. 
c. Penghapusan 
(Delete): 
Hapus 
mahasiswa 
berdasarkan 
NIM 
dengan 
mempertimbangkan kondisi node (tanpa anak, dengan satu anak, atau dengan dua 
anak). 
4. Setelah BST selesai diisi, simpan seluruh data mahasiswa ke dalam file XML dengan 
struktur yang sesuai.

<!-- page 9 -->
8 
 
5. Tampilkan hasil pencarian, penambahan, dan penghapusan mahasiswa secara 
dinamis untuk menunjukkan operasi pada BST. 
Decomposisi Kasus 2 Menjadi Unit Fungsi dan Variabel 
Kasus ini dapat dipecah menjadi beberapa unit fungsi dan variabel dengan pendekatan 
structural programming: 
1. Fungsi Utama: 
a. tambah_mahasiswa(nim, nama, jurusan): Fungsi untuk menambahkan 
data mahasiswa ke dalam BST. 
b. cari_mahasiswa(nim): Fungsi untuk mencari mahasiswa berdasarkan NIM. 
c. hapus_mahasiswa(nim): 
Fungsi 
untuk 
menghapus 
data 
mahasiswa 
berdasarkan NIM. 
d. simpan_xml(root, file_path): Fungsi untuk menyimpan data BST ke 
dalam file XML. 
e. inorder_traversal(root): Melakukan traversal inorder pada BST untuk 
menampilkan data mahasiswa secara terurut. 
2. Variabel Utama: 
a. root: Node akar dari BST. 
b. nim: Nomor Induk Mahasiswa yang digunakan sebagai kunci untuk setiap node. 
c. nama: Nama mahasiswa. 
d. jurusan: Jurusan mahasiswa. 
e. node: Objek node yang mewakili setiap data mahasiswa dalam BST. 
f. file_path: Lokasi file XML untuk menyimpan data mahasiswa. 
Rancangan Struktur XML 
Data mahasiswa akan disimpan dalam file XML dengan struktur sebagai berikut: 
<mahasiswa> 
    <data> 
        <nim>12345678</nim> 
        <nama>John Doe</nama> 
        <jurusan>Informatika</jurusan> 
    </data> 
    <data> 
        <nim>87654321</nim> 
        <nama>Jane Smith</nama> 
        <jurusan>Sistem Informasi</jurusan> 
    </data> 
    <!-- Data mahasiswa lainnya --> 
</mahasiswa> 
 
Setiap data mahasiswa akan disimpan dalam elemen <data>, yang berisi elemen 
<nim>, <nama>, dan <jurusan> sebagai atribut individu. Hasil XML akan

<!-- page 10 -->
9 
 
menyimpan data dalam bentuk yang terstruktur dan dapat dengan mudah diparse 
kembali untuk berbagai kebutuhan analisis.
