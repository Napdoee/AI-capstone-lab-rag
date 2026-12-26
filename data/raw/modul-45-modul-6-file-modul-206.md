---
source: moodle-prac.labsi.web.id/course-45/modul-6-file-Modul_206.pdf
type: modul
course_id: 45
title: modul-6-file-Modul_206
pages: 6
---

# modul-6-file-Modul_206

<!-- page 1 -->
52 
 
 
 
 
 
 
 
 
Modul Praktikum 6: Pemodelan Kelas: Properti, Metode, 
dan Anggota Kelas vs Instance 
 
Deskripsi Pertemuan 
Pada pertemuan praktikum ini, mahasiswa akan belajar memodelkan 
entitas dalam pemrograman berorientasi objek melalui penerapan konsep kelas. 
Praktikum difokuskan pada pendefinisian properti entitas menggunakan tipe data 
dan variabel yang tepat, serta pemodelan perilaku entitas melalui metode atau 
prosedur 
secara 
efektif. 
Mahasiswa 
akan 
membangun 
kelas 
yang 
merepresentasikan objek dunia nyata, kemudian mengimplementasikan atribut 
dan fungsi yang relevan untuk mendemonstrasikan pemahaman konsep OOP. 
Selain itu, mahasiswa juga akan mengeksplorasi perbedaan antara anggota

<!-- page 2 -->
53 
 
instance dan anggota kelas melalui studi kasus sederhana, seperti sistem 
manajemen data mahasiswa atau inventaris barang. Dengan pendekatan berbasis 
kasus ini, mahasiswa diharapkan mampu memahami secara konseptual dan praktis 
bagaimana perbedaan tersebut memengaruhi perilaku objek yang dibuat dari 
kelas. Praktikum ini menjadi dasar penting untuk memahami struktur dan dinamika 
kelas dalam pengembangan perangkat lunak berbasis objek. 
Syarat Kompetensi 
Mahasiswa diharapkan: 
1. Mahasiswa mampu menerapkan subrutin, metode, atau fungsi yang diberi 
nama dengan baik untuk merepresentasikan proses atau hasil sebagai 
tindakan atau perilaku. 
2. Mahasiswa mampu menggunakan kata kunci khusus dalam bahasa 
pemrograman untuk memodifikasi ketersediaan, persistensi, atau visibilitas 
dari subrutin, metode, atau fungsi.  
Standar Kompetensi 
Setelah mengikuti praktikum ini, mahasiswa diharapkan mampu: 
1. Mahasiswa mampu memodelkan properti dari suatu entitas dengan 
menggunakan tipe data dan variabel secara tepat dalam definisi kelas. 
2. Mahasiswa mampu memodelkan perilaku dari suatu entitas melalui 
penggunaan prosedur atau metode dalam definisi kelas secara efektif. 
3. Mahasiswa mampu mengidentifikasi dan menjelaskan perbedaan antara 
anggota instance dan anggota kelas secara konseptual dan praktis. 
Dasar Teori 
M emodelkan entitas menggunakan kelas, mengenali komponen utamanya 
(properti dan metode), serta membedakan antara anggota kelas dan anggota 
instance sebagai berikut: 
1. Memodelkan Properti dari Suatu Entitas 
Dalam pemrograman berorientasi objek (OOP), properti dari suatu entitas 
direpresentasikan sebagai variabel yang didefinisikan di dalam kelas. Variabel ini 
digunakan untuk menyimpan data yang menggambarkan keadaan atau 
karakteristik dari objek tersebut. Properti sering juga disebut sebagai atribut.  
a. Properti ditentukan menggunakan tipe data yang sesuai, misalnya str, int, 
float, bool, atau list. 
b. Properti biasanya diinisialisasi dalam metode __init__() sebagai bagian dari 
konstruktor kelas.

<!-- page 3 -->
54 
 
Sebagai contoh: 
 
class Mahasiswa: 
    def __init__(self, nama, nim, jurusan): 
        self.nama = nama          # Tipe data: str 
        self.nim = nim            # Tipe data: str atau int 
        self.jurusan = jurusan    # Tipe data: str 
 
# Membuat objek dari kelas Mahasiswa 
mhs1 = Mahasiswa("Andi", "123456", "Informatika") 
 
print(mhs1.nama)     # Output: Andi 
print(mhs1.nim)      # Output: 123456 
 
 
2. Memodelkan Perilaku dari Suatu Entitas 
Perilaku dari entitas dalam OOP dimodelkan melalui metode atau fungsi yang 
berada di dalam kelas. Metode ini digunakan untuk melakukan operasi tertentu 
terhadap data yang dimiliki oleh objek.  
a. Metode ditulis sebagai fungsi dengan parameter self. 
b. Digunakan untuk menjalankan aksi atau memanipulasi atribut. 
Sebagai contoh: 
 
class Mahasiswa: 
    def __init__(self, nama, nim, jurusan): 
        self.nama = nama 
        self.nim = nim 
        self.jurusan = jurusan 
 
    def tampilkan_info(self): 
        print(f"Nama: {self.nama}") 
        print(f"NIM: {self.nim}") 
        print(f"Jurusan: {self.jurusan}") 
 
# Membuat objek dan memanggil metode 
mhs1 = Mahasiswa("Andi", "123456", "Informatika") 
mhs1.tampilkan_info()

<!-- page 4 -->
55 
 
 
 
3. Identifikasi dan Penjelasan Perbedaan antara Anggota Instance dan Anggota 
Kelas 
Anggota 
Deskripsi 
Ciri 
Instance 
Variable 
Atribut yang unik untuk setiap 
objek 
Dideklarasikan 
dalam 
__init__ 
dengan 
self.atribut 
Class Variable 
Atribut yang dibagi oleh semua 
objek dari kelas yang sama 
Dideklarasikan langsung 
di dalam kelas, di luar 
__init__ 
 
a. Instance variable hanya milik objek tertentu. 
b. Class variable dimiliki oleh kelas dan dibagikan ke semua objek. 
 
class Mahasiswa: 
    universitas = "Universitas ABC"  # Class variable 
 
    def __init__(self, nama, nim): 
        self.nama = nama             # Instance variable 
        self.nim = nim               # Instance variable 
 
# Membuat dua objek 
m1 = Mahasiswa("Andi", "123") 
m2 = Mahasiswa("Budi", "456") 
 
print(m1.nama)                # Andi 
print(m2.nama)                # Budi 
print(m1.universitas)         # Universitas ABC 
print(m2.universitas)         # Universitas ABC 
 
# Mengubah class variable dari kelas 
Mahasiswa.universitas = "Universitas XYZ" 
 
print(m1.universitas)         # Universitas XYZ 
print(m2.universitas)         # Universitas XYZ 
 
 
Catatan penting:

<!-- page 5 -->
56
 
objek.
 
Studi Kasus: Sistem Manajemen Buku Perpustakaan
 
1. Propert (instance variable): judul, penulis, tahun terbit, dan status
 
 
a. tampilkan_info(): menampilkan informasi buku.
 
 
Selain itu, buatlah sebuah class variable bernama jumlah_buku yang mencatat
jumlah total buku yang dibuat dari kelas tersebut.
 
class Buku:
 
jumlah_buku = 0
 
self.judul = judul
 
self.dipinjam = False
 
def tampilkan_info(self):
 
print(f"Penulis: {self.penulis}")
print(f"Tahun: {self.tahun}")

<!-- page 6 -->
57
 
def pinjam(self):
 
 
print(f"Buku '{self.judul}' berhasil dipinjam.")
else:
 
def kembalikan(self):
if self.dipinjam:
 
print(f"Buku '{self.judul}' berhasil dikembalikan.")
else:
 
# Contoh penggunaan:
 
b1.tampilkan_info()
b2.tampilkan_info()
 
b1.kembalikan()
b1.tampilkan_info()
