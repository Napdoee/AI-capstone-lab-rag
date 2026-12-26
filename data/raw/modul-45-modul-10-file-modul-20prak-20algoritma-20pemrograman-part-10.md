---
source: moodle-prac.labsi.web.id/course-45/modul-10-file-Modul_20Prak_20Algoritma_20Pemrograman-part-10.pdf
type: modul
course_id: 45
title: modul-10-file-Modul_20Prak_20Algoritma_20Pemrograman-part-10
pages: 9
---

# modul-10-file-Modul_20Prak_20Algoritma_20Pemrograman-part-10

<!-- page 1 -->
86 
 
 
Modul Praktikum 10: Modularisasi Kode: Pengemasan dan 
Pemanfaatan Kelas dalam Namespace, Paket, dan Pustaka 
 
Deskripsi Pertemuan 
 Pada pertemuan praktikum ini, mahasiswa akan belajar bagaimana 
mengemas kelas ke dalam struktur modular seperti namespace, paket, atau 
pustaka (library) untuk meningkatkan keteraturan dan efisiensi pengelolaan kode. 
Praktikum dimulai dengan pengenalan konsep modularisasi dalam pemrograman, 
diikuti dengan praktik langsung membuat modul dan paket sederhana. Mahasiswa 
akan 
membagi program 
menjadi 
beberapa 
kelas 
terpisah, 
kemudian 
mengemasnya ke dalam struktur yang sesuai dengan konvensi bahasa 
pemrograman yang digunakan (misalnya, Python atau Java). Selain itu, mahasiswa 
juga akan mempraktikkan cara mengakses dan menggunakan kembali modul atau 
pustaka yang telah dibuat, baik dari dalam proyek yang sama maupun dari proyek 
lain. Tujuan dari praktikum ini adalah untuk membiasakan mahasiswa dengan 
prinsip pemrograman terstruktur dan reusable, serta memperkuat pemahaman 
mereka dalam membangun program yang terorganisasi dan mudah dirawat.

<!-- page 2 -->
87 
 
Syarat Kompetensi 
Sebelum mengikuti praktikum ini, mahasiswa diharapkan memiliki kompetensi 
sebagai berikut: 
1. Mahasiswa mampu mendeklarasikan dan menggunakan metode dalam 
konteks pemrograman berorientasi objek secara tepat dan sesuai dengan 
sintaksis bahasa pemrograman. 
2. Mahasiswa mampu membedakan serta mengimplementasikan pemanggilan 
metode atau fungsi berdasarkan referensi (by reference) maupun berdasarkan 
nilai (by value). 
3. Mahasiswa mampu menjelaskan serta menggunakan konsep visibilitas anggota 
(member visibility) dan penerapan modifikasi akses (access modifiers) sesuai 
dengan spesifikasi bahasa pemrograman yang digunakan. 
Standar Kompetensi 
Setelah menyelesaikan modul ini, mahasiswa diharapkan mencapai standar 
kompetensi minimal sebagai berikut: 
1. Mahasiswa mampu mengemas kelas ke dalam struktur modular seperti 
namespace, paket, atau pustaka (library) untuk mendukung penggunaan 
kembali dan pengelolaan kode secara efisien. 
2. Mahasiswa mampu mengakses dan menggunakan kelas-kelas yang telah 
dikemas dalam namespace, paket, atau pustaka dengan benar sesuai dengan 
konvensi bahasa pemrograman 
 
Dasar Teori 
1. Mengemas Kelas ke dalam Struktur Modular (Namespace, Paket, atau 
Pustaka)  
a. Modularisasi dalam Pemrograman 
Modularisasi adalah proses memecah program besar menjadi bagian-bagian 
kecil (modul) yang lebih mudah dikelola, diuji, dan digunakan kembali. Dalam 
Python, modularisasi dapat dilakukan dengan: 
 
1. Namespace: ruang lingkup penamaan (seperti nama variabel atau 
fungsi). 
2. Modul: file Python (.py) yang berisi fungsi, kelas, dan variabel. 
3. Paket: folder berisi modul-modul dan file __init__.py. 
4. Pustaka (Library): kumpulan paket yang dikembangkan untuk tujuan 
tertentu.

<!-- page 3 -->
88 
 
b. Contoh Modularisasi Kode dengan Kelas 
Struktur Folder: 
 
project/ 
│ 
├── main.py 
└── geometry/ 
    ├── __init__.py 
    └── circle.py 
 
 
File circle.py 
 
import math 
 
class Circle: 
    def __init__(self, radius): 
        self.radius = radius 
 
    def area(self): 
        return math.pi * self.radius ** 2 
 
    def circumference(self): 
        return 2 * math.pi * self.radius 
 
 
File __init__.py 
 
from .circle import Circle 
 
Dengan __init__.py, direktori geometry dikenali sebagai paket Python. 
 
2. Mengakses dan Menggunakan Kelas dari Modul atau Paket  
Setelah kelas dikemas dalam modul/paket, kita bisa mengimpornya dengan 
berbagai cara sesuai konvensi Python: 
c. Mengimpor dan Menggunakan Kelas dari Paket: 
File main.py:

<!-- page 4 -->
from geometry import Circle
 
 
d. 
from geometry.circle import Circle
 
 
 
direktori lokal.
 
 
b. Mendukung code reuse (penggunaan kembali kode).
c.
Mempermudah debugging dan pengujian unit.
 
 
Pengemasan kelas ke dalam struktur modular (paket/library)
Struktur Direktori Proyek:
 
├──main.py
└──shapes/

<!-- page 5 -->
90 
 
File shapes/circle.py 
 
import math 
 
class Circle: 
    def __init__(self, radius): 
        self.radius = radius 
 
    def area(self): 
        return math.pi * self.radius ** 2 
 
    def circumference(self): 
        return 2 * math.pi * self.radius 
 
 
File shapes/rectangle.py 
 
class Rectangle: 
    def __init__(self, width, height): 
        self.width = width 
        self.height = height 
 
    def area(self): 
        return self.width * self.height 
 
    def perimeter(self): 
        return 2 * (self.width + self.height) 
 
 
File shapes/__init__.py 
 
from .circle import Circle 
from .rectangle import Rectangle 
 
 
Fungsi dari __init__.py adalah untuk menjadikan shapes sebagai paket Python dan 
memungkinkan impor langsung seperti: 
 
from shapes import Circle, Rectangle

<!-- page 6 -->
# Objek Lingkaran
 
 
print(f" - Keliling : {circle.circumference():.2f}")
 
rectangle = Rectangle(width=4, height=6)
print("\nPersegi Panjang:")
 
Output yang Diharapkan:
 
- Luas
: 78.54
 
 
- Keliling : 20
 
Kasus 2

<!-- page 7 -->
92 
 
Menunjukkan bagaimana mengimpor dan menggunakan kelas dari modul/paket 
buatan sendiri secara benar dan rapi, sesuai struktur dan konvensi. 
Struktur Folder Proyek: 
 
geometry_app/ 
│ 
├── app.py 
└── geometry/ 
    ├── __init__.py 
    ├── square.py 
    └── triangle.py 
 
 
File geometry/square.py 
 
class Square: 
    def __init__(self, side): 
        self.side = side 
 
    def area(self): 
        return self.side * self.side 
 
    def perimeter(self): 
        return 4 * self.side 
 
 
File geometry/triangle.py 
 
class Triangle: 
    def __init__(self, base, height): 
        self.base = base 
        self.height = height 
 
    def area(self): 
        return 0.5 * self.base * self.height 
 
 
File geometry/__init__.py

<!-- page 8 -->
93 
 
 
from .square import Square 
from .triangle import Triangle 
 
Dengan isi ini, kita bisa mengakses kelas langsung dari paket geometry seperti: 
 
from geometry import Square, Triangle 
 
 
File app.py (Program Utama) 
 
# Mengakses kelas dari namespace/paket geometry 
from geometry import Square, Triangle 
 
# Gunakan Square 
sq = Square(4) 
print("Persegi:") 
print(f"  - Luas: {sq.area()}") 
print(f"  - Keliling: {sq.perimeter()}") 
 
# Gunakan Triangle 
tr = Triangle(5, 3) 
print("\nSegitiga:") 
print(f"  - Luas: {tr.area()}") 
 
 
Output Program: 
 
Persegi: 
  - Luas: 16 
  - Keliling: 16 
 
Segitiga: 
  - Luas: 7.5 
 
Penjelasan Konvensi: 
a. Struktur direktori mengikuti praktik Pythonic (paket = folder + __init__.py). 
b. Nama file dan kelas menggunakan snake_case.py dan CamelCase, sesuai 
PEP8.

<!-- page 9 -->
94
