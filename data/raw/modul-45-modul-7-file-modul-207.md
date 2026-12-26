---
source: moodle-prac.labsi.web.id/course-45/modul-7-file-Modul_207.pdf
type: modul
course_id: 45
title: modul-7-file-Modul_207
pages: 7
---

# modul-7-file-Modul_207

<!-- page 1 -->
61 
 
 
Modul Praktikum 7: Dasar Pemodelan Entitas dan 
Instansiasi Objek dengan Kelas dan Prototipe 
 
Deskripsi Pertemuan 
Pada pertemuan praktikum ini, mahasiswa akan mempelajari dasar-dasar 
pemrograman berorientasi objek (OOP) dengan fokus pada pemodelan entitas 
melalui kelas dan objek. Mahasiswa diarahkan untuk memahami bagaimana 
merepresentasikan properti suatu entitas secara tepat menggunakan tipe data dan 
variabel dalam definisi kelas. Selanjutnya, mahasiswa akan mempraktikkan cara 
melakukan instansiasi objek dari kelas yang telah dibuat, sesuai dengan prinsip 
OOP. Praktikum juga mencakup penjelasan dan demonstrasi proses instansiasi 
objek, baik melalui pendekatan kelas maupun menggunakan prototipe, untuk 
memberikan pemahaman menyeluruh tentang konsep dasar OOP. Melalui latihan 
langsung dan studi kasus sederhana, mahasiswa diharapkan mampu 
mengimplementasikan konsep-konsep tersebut dalam kode program dan 
membangun struktur data yang merepresentasikan objek dunia nyata. Pertemuan 
ini menjadi landasan penting dalam pengembangan aplikasi berbasis objek secara 
modular dan terstruktur..

<!-- page 2 -->
62 
 
Syarat Kompetensi 
Mahasiswa diharapkan: 
1. Mahasiswa mampu memodelkan properti dari suatu entitas dengan 
menggunakan tipe data dan variabel secara tepat dalam definisi kelas. 
2. Mahasiswa mampu memodelkan perilaku dari suatu entitas melalui 
penggunaan prosedur atau metode dalam definisi kelas secara efektif. 
3. Mahasiswa mampu mengidentifikasi dan menjelaskan perbedaan antara 
anggota instance dan anggota kelas secara konseptual dan praktis.  
Standar Kompetensi 
Setelah mengikuti praktikum ini, mahasiswa diharapkan mampu: 
1. Mahasiswa mampu memodelkan properti dari suatu entitas dengan 
menggunakan tipe data dan variabel secara tepat dalam definisi kelas. 
2. Mahasiswa mampu melakukan operasi instansiasi objek sesuai dengan 
prinsip pemrograman berorientasi objek. 
3. Mahasiswa mampu menjelaskan dasar penggunaan kelas dalam proses 
instansiasi objek. 
4. Mahasiswa mampu menjelaskan dasar penggunaan prototipe dalam 
proses instansiasi objek. 
 
Dasar Teori 
 
Modelkan Properti dari Suatu Entitas dengan Menggunakan Tipe Data dan 
Variabel secara Tepat dalam Definisi Kelas. 
Kelas (class) adalah cetak biru (blueprint) dari objek yang mendefinisikan 
atribut dan perilaku dari suatu entitas. Properti entitas dimodelkan dalam kelas 
sebagai atribut menggunakan tipe data yang sesuai, seperti str, int, float, bool, list, 
dan lain-lain. 
Contoh Kode: 
 
class Mahasiswa: 
    def __init__(self, nama: str, nim: str, angkatan: int): 
        self.nama = nama            # tipe: str 
        self.nim = nim              # tipe: str 
        self.angkatan = angkatan    # tipe: int

<!-- page 3 -->
63 
 
 
 
Penjelasan: 
1. Kelas Mahasiswa memiliki tiga atribut: nama, nim, dan angkatan. 
2. Konstruktor init menerima tiga parameter bertipe string dan integer 
sesuai jenis datanya. 
Pada Operasi Instansiasi Objek Sesuai dengan Prinsip Pemrograman 
Berorientasi Objek. Instansiasi adalah proses pembuatan objek dari kelas. Setiap 
objek akan memiliki nilai properti tersendiri dan bersifat independen satu sama 
lain. 
Contoh Kode: Membuat objek dari kelas Mahasiswa 
 
mahasiswa1 = Mahasiswa("Andi", "12345678", 2022) 
mahasiswa2 = Mahasiswa("Budi", "87654321", 2023) 
 
 
Penjelasan: 
1. mahasiswa1 dan mahasiswa2 adalah objek yang dibuat dari kelas 
Mahasiswa. 
2. Setiap objek memiliki nilai atribut masing-masing (nama, nim, dan 
angkatan). 
Menampilkan data masing-masing mahasiswa: 
 
print(mahasiswa1.nama)       # Output: Andi 
print(mahasiswa2.angkatan)   # Output: 2023 
 
 
Implementasi Dasar Penggunaan Kelas dalam Proses Instansiasi Objek: 
Kelas tidak hanya memiliki atribut, tapi juga bisa memiliki metode (fungsi 
di dalam kelas) yang mendeskripsikan perilaku objek. 
Contoh Kode: 
 
class Mobil: 
    def __init__(self, merk: str, warna: str):

<!-- page 4 -->
64 
 
        self.merk = merk 
        self.warna = warna 
 
    def info(self): 
        print(f"Mobil {self.merk} berwarna {self.warna}") 
 
 
Penjelasan: 
1. Kelas Mobil memiliki dua atribut: merk dan warna. 
2. Metode info() merupakan fungsi di dalam kelas yang digunakan untuk 
menampilkan informasi objek secara terformat. 
 
Instansiasi Objek: 
 
mobil_saya = Mobil("Toyota", "Merah") 
mobil_saya.info() 
 
 
Memanggil metode objek: 
Kode Lenkap dengan komentar keterangan: 
 
class Mobil: 
    def __init__(self, merk: str, warna: str): 
        self.merk = merk 
        self.warna = warna 
 
    def info(self): 
        print(f"Mobil {self.merk} berwarna {self.warna}") 
 
# Instansiasi objek dari kelas Mobil 
mobil_saya = Mobil("Toyota", "Merah") 
 
# Memanggil metode info() dari objek 
mobil_saya.info() 
 
Mobil Toyota berwarna Merah

<!-- page 5 -->
65
 
a. Objek mobil_saya dibuat dari kelas Mobil.
 
mobil_saya.info()
 
import copy
 
def __init__(self, judul: str, pengarang: str):
self.judul = judul
 
 
buku_asli = Buku("Pemrograman Python", "Dian")
 
# Mengubah salah satu atribut pada objek duplikat
buku_duplikat.judul = "Pemrograman Python Lanjutan"
 
 
 
Buku Asli
: Pemrograman Python
 
Penjelasan:

<!-- page 6 -->
66
 
t dak saling terhubung (deep copy).
 
tanpa memengaruhi objek asli.
 
STUDI KASUS 2: Produk Toko Online
 
Program Produk:
 
a. Memodelkan propert dari suatu ent tas menggunakan t pe data
 
 
 
class Produk:
 
self.kategori = kategori # t pe: str
 
 
print(f"Produk: {self.nama}")
 
print(f"Harga: Rp{self.harga:,.2f}")
 
3. Instansiasi Objek & Pemanggilan Metode:

<!-- page 7 -->
67
 
# Menampilkan informasi produk
produk1.info_produk()
 
 
Produk: Kemeja Flanel
Kategori: Pakaian
Harga: Rp179,000.00
Stok tersedia: 25 unit
 
Stok tersedia: 40 unit
 
 
 
b. Objek dibuat dengan cara instansiasi menggunakan konstruktor.
