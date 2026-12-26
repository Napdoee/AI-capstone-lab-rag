---
source: moodle-prac.labsi.web.id/course-45/modul-8-file-Modul_20Prak_20Algoritma_20Pemrograman-part-8.pdf
type: modul
course_id: 45
title: modul-8-file-Modul_20Prak_20Algoritma_20Pemrograman-part-8
pages: 7
---

# modul-8-file-Modul_20Prak_20Algoritma_20Pemrograman-part-8

<!-- page 1 -->
70 
 
 
 
 
 
Modul Praktikum 8: Instansiasi Objek dan Fitur OOP Dasar 
 
Deskripsi Pertemuan 
Pada pertemuan praktikum ini, mahasiswa akan mempelajari cara 
menginstansiasi objek menggunakan konstruktor serta mengaplikasikan operator 
yang relevan sesuai dengan sintaks dan semantik bahasa pemrograman yang 
digunakan. Praktikum difokuskan pada penerapan konsep dasar pemrograman 
berorientasi objek, termasuk pemanfaatan konstruktor default maupun 
konstruktor dengan parameter. Mahasiswa juga akan mengeksplorasi fitur-fitur 
bahasa pemrograman seperti overloading, penggunaan this, serta operasi 
terhadap objek. Melalui studi kasus yang sederhana, mahasiswa diminta untuk 
merancang kelas, membuat objek, serta mengimplementasikan interaksi antar 
objek menggunakan metode dan operator. Praktikum ini bertujuan agar 
mahasiswa tidak hanya memahami secara teoritis konsep OOP, tetapi juga mampu 
menerapkannya secara langsung dalam penulisan program yang terstruktur dan 
efisien. Diharapkan setelah praktikum ini, mahasiswa mampu menghubungkan 
konsep abstrak pemrograman dengan implementasi riil dalam kode. 
Syarat Kompetensi 
 Mahasiswa diharapkan:

<!-- page 2 -->
71 
 
1. Mahasiswa mampu memodelkan properti dari suatu entitas dengan 
menggunakan tipe data dan variabel secara tepat dalam definisi kelas. 
2. Mahasiswa mampu melakukan operasi instansiasi objek sesuai dengan prinsip 
pemrograman berorientasi objek. 
3. Mahasiswa mampu menjelaskan dasar penggunaan kelas dalam proses 
instansiasi objek. 
4. Mahasiswa mampu menjelaskan dasar penggunaan prototipe dalam proses 
instansiasi objek. 
Standar Kompetensi 
Setelah mengikuti praktikum ini, mahasiswa diharapkan mampu: 
1. Mahasiswa mampu menginstansiasi objek dengan menggunakan 
konstruktor dan operator terkait secara tepat sesuai dengan sintaks dan 
semantik bahasa pemrograman. 
2. Mahasiswa mampu mengimplementasikan fitur bahasa pemrograman 
yang berkaitan dengan. 
 
Dasar Teori 
Pertemuan ini membahas dua konsep utama dalam pemrograman berorientasi 
objek (OOP) 
1. Instansiasi Objek & Konstruktor:  
Instansiasi objek adalah proses membuat objek (instance) dari suatu kelas. 
Konstruktor (biasanya metode init dalam Python) digunakan untuk 
menginisialisasi nilai-nilai awal dari atribut objek saat objek dibuat. 
2. Operator & Fitur Bahasa Pemrograman:  
Operator (seperti +, ==, <, dll) bisa diimplementasikan ulang untuk objek 
menggunakan operator overloading melalui metode khusus. Selain itu, 
fitur seperti method instance, class method, static method, dan 
encapsulation juga bagian penting dari OOP. 
 
Materi dan Penjelasan Bertahap 
Tahap 1 – Pembuatan Kelas dan Instansiasi Objek 
Tahap 2 – Menambahkan Method dan Enkapsulasi 
Tahap 3 – Operator Overloading

<!-- page 3 -->
72 
 
Tahap 4 – Static Method dan Class Method 
Program Lengkap Python: Implementasi OOP Bertahap 
class Mahasiswa: # Atribut kelas (class variable) jumlah_mahasiswa = 0: 
 
# Tahap 1 – Konstruktor dan Instansiasi Objek 
def __init__(self, nama, nim, nilai): 
    # Tahap 2 – Enkapsulasi menggunakan atribut privat 
    self.__nama = nama 
    self.__nim = nim 
    self.__nilai = nilai 
 
    Mahasiswa.jumlah_mahasiswa += 1 
 
# Tahap 2 – Method untuk menampilkan data (akses atribut privat) 
def tampilkan_data(self): 
    return f"Nama: {self.__nama}, NIM: {self.__nim}, Nilai: {self.__nilai}" 
 
# Getter untuk nama 
def get_nama(self): 
    return self.__nama 
 
# Setter untuk nilai 
def set_nilai(self, nilai_baru): 
    self.__nilai = nilai_baru 
 
# Tahap 3 – Operator Overloading (bandingkan nilai) 
def __gt__(self, other): 
    return self.__nilai > other.__nilai 
 
def __eq__(self, other): 
    return self.__nilai == other.__nilai 
 
# Tahap 4 – Class Method 
@classmethod 
def total_mahasiswa(cls): 
    return cls.jumlah_mahasiswa 
 
# Tahap 4 – Static Method 
@staticmethod 
def salam(): 
    print("Selamat datang di kelas Pemrograman Berorientasi Objek!")

<!-- page 4 -->
73 
 
Output yang Diharapkan: 
 
Nama: Andi, NIM: 123456, Nilai: 85 
Nama: Budi, NIM: 654321, Nilai: 90 
Setelah nilai diubah: 
Nama: Andi, NIM: 123456, Nilai: 95 
Andi memiliki nilai lebih tinggi dari Budi 
Selamat datang di kelas Pemrograman Berorientasi Objek! 
Total mahasiswa: 2 
 
 
Praktikum Tertuntun: Instansiasi objek dengan konstruktor 
 
Contoh Program: 
 
class Mahasiswa: 
    def __init__(self, nama, nim, jurusan): 
        self.nama = nama 
        self.nim = nim 
        self.jurusan = jurusan 
 
    def tampilkan_data(self): 
        print(f"Nama     : {self.nama}") 
        print(f"NIM      : {self.nim}") 
        print(f"Jurusan  : {self.jurusan}") 
 
# Instansiasi objek dengan konstruktor 
mhs1 = Mahasiswa("Andi Saputra", "12345678", "Teknik Informatika") 
mhs2 = Mahasiswa("Rina Kusuma", "87654321", "Sistem Informasi") 
 
# Menampilkan data mahasiswa 
print("Data Mahasiswa 1:") 
mhs1.tampilkan_data() 
 
print("\nData Mahasiswa 2:") 
mhs2.tampilkan_data() 
 
 
Output yang Diharapkan:

<!-- page 5 -->
74 
 
 
Data Mahasiswa 1: 
Nama     : Andi Saputra 
NIM      : 12345678 
Jurusan  : Teknik Informatika 
 
Data Mahasiswa 2: 
Nama     : Rina Kusuma 
NIM      : 87654321 
Jurusan  : Sistem Informasi 
 
 
Kesimpulan: 
1. Kode ini mendemonstrasikan pembuatan kelas Mahasiswa dengan 
konstruktor untuk inisialisasi atribut. 
2. Dua objek Mahasiswa diinstansiasi, dan data mahasiswa ditampilkan 
dengan menggunakan metode tampilkan_data(). 
 
Praktikum Mandiri: Penggunaan Prototipe dalam Instansiasi Objek 
  
Berikut adalah program Python lengkap yang mendemonstrasikan penggunaan 
prototipe dalam instansiasi objek. Meskipun Python tidak memiliki sistem 
inheritance berbasis prototipe seperti di JavaScript, kita dapat mensimulasikan 
konsep prototipe dengan cara menyalin atau menggandakan objek yang sudah ada 
(cloning). 
Kita akan menggunakan modul copy untuk menyalin objek yang sudah ada dan 
mengubah beberapa atribut untuk menunjukkan prototipe. 
Program Python: Penggunaan Prototipe dalam Instansiasi Objek: 
 
import copy 
 
class Kendaraan: 
    def __init__(self, merk, warna, roda): 
        self.merk = merk 
        self.warna = warna 
        self.roda = roda

<!-- page 6 -->
75 
 
    def tampilkan_info(self): 
        print(f"Kendaraan: {self.merk}, Warna: {self.warna}, Jumlah Roda: 
{self.roda}") 
 
# Instansiasi objek prototipe 
kendaraan_prototipe = Kendaraan("Toyota", "Merah", 4) 
print("Objek kendaraan_prototipe:") 
kendaraan_prototipe.tampilkan_info() 
 
# Menggunakan prototipe untuk membuat objek baru dengan sedikit 
modifikasi 
kendaraan_baru = copy.deepcopy(kendaraan_prototipe) 
kendaraan_baru.merk = "Honda" 
kendaraan_baru.warna = "Hitam" 
 
print("\nObjek kendaraan_baru (hasil clone dari kendaraan_prototipe):") 
kendaraan_baru.tampilkan_info() 
 
# Tampilkan objek kendaraan_prototipe untuk membuktikan bahwa itu tidak 
berubah 
print("\nObjek kendaraan_prototipe setelah cloning:") 
kendaraan_prototipe.tampilkan_info() 
 
 
Penjelasan: 
1. Kelas Kendaraan: Kelas ini memiliki konstruktor yang menerima tiga 
parameter: merk, warna, dan roda. Ini digunakan untuk menginisialisasi 
atribut kendaraan. Metode tampilkan_info() menampilkan informasi 
kendaraan. 
2. Instansiasi Objek Prototipe (kendaraan_prototipe): Objek pertama 
kendaraan_prototipe diinstansiasi dengan menggunakan konstruktor kelas 
Kendaraan. 
3. Cloning Objek (kendaraan_baru): Objek kendaraan_baru dibuat dengan 
cara menyalin objek kendaraan_prototipe menggunakan deepcopy() dari 
modul 
copy. 
Setelah 
menyalin, 
beberapa 
atribut 
objek 
baru 
(kendaraan_baru) dimodifikasi (merk dan warna). 
4. Menampilkan 
Data: 
Metode 
tampilkan_info() 
dipanggil 
untuk 
menampilkan informasi kedua objek, memastikan bahwa objek baru 
(kendaraan_baru) adalah hasil dari penyalinan objek prototipe, dan objek 
prototipe (kendaraan_prototipe) tetap tidak berubah.

<!-- page 7 -->
Output yang Diharapkan:
 
 
Objek kendaraan_baru (hasil clone dari kendaraan_protot pe):
Kendaraan: Honda, Warna: Hitam, Jumlah Roda: 4
 
 
1. Program ini mendemonstrasikan cara menyalin objek untuk menciptakan
objek baru berdasarkan protot pe.
