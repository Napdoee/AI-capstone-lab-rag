---
source: moodle-prac.labsi.web.id/course-45/modul-9-file-Modul_20Prak_20Algoritma_20Pemrograman-part-9.pdf
type: modul
course_id: 45
title: modul-9-file-Modul_20Prak_20Algoritma_20Pemrograman-part-9
pages: 8
---

# modul-9-file-Modul_20Prak_20Algoritma_20Pemrograman-part-9

<!-- page 1 -->
77 
 
 
 
 
 
 
 
 
Modul Praktikum 9: Pengenalan Metode dan Visibilitas 
Anggota dalam Pemrograman Berorientasi Objek 
 
Deskripsi Pertemuan  
Pada pertemuan praktikum ini, mahasiswa akan mempelajari dan 
mengimplementasikan konsep dasar pemrograman berorientasi objek, dengan 
fokus pada penggunaan metode, mekanisme pemanggilan metode, serta 
pengaturan visibilitas anggota kelas. Mahasiswa akan berlatih mendeklarasikan 
metode secara tepat sesuai sintaksis bahasa pemrograman yang digunakan, lalu 
menggunakannya dalam konteks pemrograman yang sesuai. Praktikum ini juga 
memperkenalkan perbedaan antara pemanggilan metode by value dan by

<!-- page 2 -->
78 
 
reference, serta bagaimana masing-masing memengaruhi data dan perilaku 
program. Selain itu, mahasiswa akan mengamati dan mengimplementasikan 
pengaturan access modifier seperti public, private, dan protected untuk 
mengontrol visibilitas atribut dan metode dalam kelas. Melalui latihan studi kasus 
dan eksplorasi kode, mahasiswa diharapkan memahami pentingnya struktur dan 
pengorganisasian program dalam paradigma berorientasi objek. 
Syarat Kompetensi 
 
Mahasiswa diharapkan sudah memiliki kompetensi dasar berikut sebelum 
mengikuti praktikum ini: 
1. Mahasiswa mampu menginstansiasi objek dengan menggunakan 
konstruktor dan operator terkait secara tepat sesuai dengan sintaks dan 
semantik bahasa pemrograman. 
2. Mahasiswa mampu mengimplementasikan fitur bahasa pemrograman 
yang berkaitan dengan.  
Standar Kompetensi 
 
Setelah menyelesaikan praktikum ini, mahasiswa diharapkan mencapai 
kompetensi minimal berikut: 
1. Mahasiswa mampu mendeklarasikan dan menggunakan metode dalam 
konteks pemrograman berorientasi objek secara tepat dan sesuai dengan 
sintaksis bahasa pemrograman. 
2. Mahasiswa mampu membedakan serta mengimplementasikan pemanggilan 
metode atau fungsi berdasarkan referensi (by reference) maupun berdasarkan 
nilai (by value). 
3. Mahasiswa mampu menjelaskan serta menggunakan konsep visibilitas anggota 
(member visibility) dan penerapan modifikasi akses (access modifiers) sesuai 
dengan spesifikasi bahasa pemrograman yang digunakan. 
Dasar Teori 
1. Deklarasi dan Penggunaan Metode dalam OOP (Object-Oriented 
Programming) 
Dalam pemrograman berorientasi objek (OOP), metode adalah fungsi yang 
didefinisikan di dalam kelas dan digunakan untuk memanipulasi data atau 
memberikan perilaku tertentu kepada objek. 
Metode pertama yang penting adalah __init__(), yaitu konstruktor, dan self, 
yang mewakili objek itu sendiri.

<!-- page 3 -->
79 
 
Sintaks Dasar: 
 
class NamaKelas: 
    def __init__(self, parameter): 
        self.atribut = parameter 
 
    def nama_metode(self): 
        # aksi 
        print("Ini adalah metode dari kelas") 
 
 
Contoh: 
 
class Mahasiswa: 
    def __init__(self, nama, nim): 
        self.nama = nama 
        self.nim = nim 
 
    def tampilkan_info(self): 
        print(f"Nama: {self.nama}, NIM: {self.nim}") 
 
# Membuat objek 
mhs1 = Mahasiswa("Andi", "123456") 
mhs1.tampilkan_info() 
 
 
2. Pemanggilan Metode by Value vs by Reference:  
Python pada dasarnya menggunakan pass-by-object-reference, atau sering 
disebut juga pass-by-assignment. Namun, untuk memahami konsep by 
value dan by reference: 
a. Tipe data primitif (int, float, str) → berperilaku seperti by value 
b. Tipe data kompleks (list, dict, objek) → berperilaku seperti by 
reference 
Contoh by value (immutable object): 
 
def ubah_nilai(x): 
    x = x + 10 
    print("Nilai di dalam fungsi:", x)

<!-- page 4 -->
80 
 
 
nilai = 5 
ubah_nilai(nilai) 
print("Nilai di luar fungsi:", nilai) 
 
 
Output: 
 
Nilai di dalam fungsi: 15 
Nilai di luar fungsi: 5 
 
 
Contoh by reference (mutable object): 
 
def tambah_elemen(data): 
    data.append(4) 
    print("Data di dalam fungsi:", data) 
 
daftar = [1, 2, 3] 
tambah_elemen(daftar) 
print("Data di luar fungsi:", daftar) 
 
 
Output: 
 
Data di dalam fungsi: [1, 2, 3, 4] 
Data di luar fungsi: [1, 2, 3, 4] 
 
 
3. Konsep Visibilitas Anggota dan Access Modifiers 
Python tidak memiliki sistem access modifier yang ketat seperti Java atau 
C++, tetapi mendukung konvensi: 
a. Public: atribut/metode yang dapat diakses dari mana saja. Tidak 
diawali garis bawah. 
b. Protected: 
diawali 
dengan 
satu 
garis 
bawah 
_atribut, 
mengindikasikan bahwa itu sebaiknya tidak diakses langsung dari 
luar kelas.

<!-- page 5 -->
81
 
Contoh:
 
def __init__(self, nama, saldo):
 
 
def tampilkan_info(self):
 
def cek_pin(self):
 
akun = AkunBank("Budi", 1000000)
print(akun.nama)
# Bisa diakses
 
akun.cek_pin()
# Bisa diakses lewat metode
 
 
adalah
 
program
 
 
yang
 
1. Deklarasi dan penggunaan metode dalam OOP
 
 
class Produk:
 
self.harga = harga
 
print(f"Produk: {self.nama}, Harga: {self.harga}")

<!-- page 6 -->
82 
 
 
    def ubah_harga(self, harga_baru): 
        self.harga = harga_baru 
        print(f"Harga {self.nama} diubah menjadi {self.harga}") 
 
# Fungsi dengan parameter bertipe immutable (int) - by value 
def diskon_harga(harga): 
    harga = harga * 0.9  # Diskon 10% 
    print(f"Harga setelah diskon (dalam fungsi): {harga}") 
 
# Fungsi dengan parameter bertipe mutable (objek) - by reference 
def diskon_produk(produk): 
    produk.harga *= 0.9 
    print(f"Harga produk setelah diskon (dalam fungsi): {produk.harga}") 
 
# ======================== 
# Program Utama 
# ======================== 
# Membuat objek produk 
produk1 = Produk("Laptop", 10000000) 
 
# Menampilkan info awal 
produk1.tampilkan_info() 
 
# Pemanggilan fungsi dengan by value (nilai harga int) 
diskon_harga(produk1.harga) 
print(f"Harga setelah fungsi by value: {produk1.harga}")  # Tetap sama 
 
# Pemanggilan fungsi dengan by reference (objek Produk) 
diskon_produk(produk1) 
print(f"Harga setelah fungsi by reference: {produk1.harga}")  # Berubah 
 
# Mengubah harga menggunakan metode dalam kelas 
produk1.ubah_harga(8500000) 
 
# Menampilkan info akhir 
produk1.tampilkan_info() 
 
 
Penjelasan: 
a. Produk adalah kelas dengan metode tampilkan_info() dan ubah_harga(). 
b. diskon_harga() menerima int → tidak mengubah nilai asli (by value).

<!-- page 7 -->
c. diskon_produk() menerima objek →memodif kasi langsung atribut objek
 
d. Objek produk1 digunakan untuk menunjukkan perbedaan efek kedua cara
pemanggilan tersebut.
 
Berikut adalah contoh program Python yang mengimplementasikan konsep
visibilitas anggota (member visibility) dan access modif ers sesuai dengan gaya
Python:
 
def __init__(self, nama, saldo_awal):
 
 
self.__pin = "1234"
# Private at ribute (name mangling)
# Public method
def tampilkan_info(self):
 
 
# Protected method (konvensi)
 
 
# Private method
 
# Public method untuk mengakses private method
def tarik_tunai(self, jumlah, pin_input):
 
self._saldo -= jumlah

<!-- page 8 -->
84 
 
                print(f"Penarikan berhasil. Sisa saldo: {self._saldo}") 
            else: 
                print("Saldo tidak cukup.") 
        else: 
            print("PIN salah.") 
 
# ======================== 
# Program Utama 
# ======================== 
akun1 = AkunBank("Dina", 500000) 
 
# Mengakses public attribute dan method 
akun1.tampilkan_info() 
print("Nama Nasabah:", akun1.nama) 
 
# Mengakses protected attribute (tidak direkomendasikan, tapi bisa) 
print("Saldo (akses protected):", akun1._saldo) 
 
# Mengakses private attribute langsung (akan error) 
# print(akun1.__pin)  # Akan error: AttributeError 
 
# Mengakses private attribute dengan name mangling (tidak disarankan) 
print("PIN (akses paksa):", akun1._AkunBank__pin) 
 
# Mengakses protected method (bisa, tapi tidak disarankan) 
akun1._tambah_saldo(100000) 
 
# Mengakses private method melalui metode publik 
akun1.tarik_tunai(200000, "1234")  # PIN benar 
akun1.tarik_tunai(100000, "0000")  # PIN salah 
 
 
Penjelasan: 
1. self.nama → public, bisa diakses dari mana saja. 
2. self._saldo → protected, secara konvensi tidak diakses langsung dari luar 
kelas, tapi tetap bisa. 
3. self.__pin → private, tidak bisa diakses langsung, hanya lewat metode 
publik. 
4. __verifikasi_pin() → metode private, hanya bisa dipanggil dari dalam kelas. 
5. tarik_tunai() → metode publik yang mengakses metode private.
