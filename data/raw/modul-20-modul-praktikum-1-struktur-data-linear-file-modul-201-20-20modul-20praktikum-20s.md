---
source: moodle-prac.labsi.web.id/course-20/modul-praktikum-1-struktur-data-linear-file-Modul_201_20-_20Modul_20Praktikum_20Struktur_20Data_202025.pdf
type: modul
course_id: 20
title: modul-praktikum-1-struktur-data-linear-file-Modul_201_20-_20Modul_20Praktikum_20Struktur_20Data_202025
pages: 12
---

# modul-praktikum-1-struktur-data-linear-file-Modul_201_20-_20Modul_20Praktikum_20Struktur_20Data_202025

<!-- page 1 -->
1

<!-- page 2 -->
1 
 
 
Modul Praktikum 1 : Pengantar Struktur 
Data Linear 
Deskripsi Pertemuan 
Pada pertemuan ini, mahasiswa akan diperkenalkan dengan konsep dasar struktur data 
linear serta cara mengimplementasikannya menggunakan bahasa pemrograman Python. 
Pertemuan ini dibagi menjadi dua bagian utama berdasarkan dua studi kasus berbeda. 
Studi Kasus 1: Pengelolaan Daftar Belanja dengan List dan Tuple 
Mahasiswa akan belajar bagaimana menggunakan list dan tuple dalam Python untuk 
mengelola data. 
a. List digunakan untuk menyimpan data yang dinamis, di mana penambahan, 
penghapusan, dan pencarian item sering terjadi. 
b. Tuple digunakan untuk menyimpan informasi produk yang bersifat statis atau 
tidak berubah, seperti nama dan harga barang. 
Data daftar belanja akan disimpan dalam file JSON. Mahasiswa akan mempelajari: 
a. Cara membaca dan menulis data ke dalam file JSON. 
b. Teknik serialisasi dan deserialisasi data agar program dapat menyimpan dan 
memuat daftar belanja secara berkelanjutan. 
c. Implementasi fitur penambahan, penghapusan, dan pencarian item dalam daftar 
belanja. 
Studi Kasus 2: Implementasi Sistem Antrian dengan Array dan Linked List 
Pada bagian ini, mahasiswa akan mengeksplorasi dua struktur data linear, yaitu array 
dan linked list, untuk membangun sistem antrian (queue).

<!-- page 3 -->
2 
 
a. Array menawarkan alokasi memori tetap dan akses elemen yang cepat tetapi 
tidak efisien untuk operasi yang sering mengubah ukuran data. 
b. Linked list memungkinkan penambahan dan penghapusan elemen secara 
dinamis namun membutuhkan lebih banyak memori karena pointer tambahan 
di setiap node. 
Mahasiswa akan diinstruksikan untuk secara mandiri mengimplementasikan 
penyimpanan data menggunakan struktur XML. Mereka akan mempelajari: 
a. Cara memformat dan memanipulasi data dalam XML. 
b. Perbandingan antara array dan linked list dari segi efisiensi operasi dalam 
konteks sistem antrian. 
c. Eksperimen sederhana untuk mengukur waktu eksekusi operasi pencarian, 
penambahan, dan penghapusan pada kedua struktur data. 
Melalui kedua studi kasus ini, mahasiswa diharapkan dapat memahami konsep dasar 
struktur data linear dan mampu memilih struktur data yang tepat berdasarkan 
karakteristik data dan kebutuhan operasi. Selain itu, mereka akan terbiasa bekerja 
dengan format JSON dan XML, yang sering digunakan dalam pengembangan aplikasi 
modern. 
Syarat Kompetensi 
Memahami konsep dasar struktur data linear, operasi dasar pada list, tuple, dan array. 
Standar Kompetensi 
1. Mampu mengimplementasikan operasi penambahan, penghapusan, dan pencarian 
elemen pada list dan array dalam Python. 
2. Mampu membandingkan efisiensi waktu eksekusi operasi pencarian pada list dan 
array melalui pengukuran eksperimental. 
3. Mampu memilih struktur data yang tepat (list atau tuple) berdasarkan sifat data yang 
akan disimpan dan operasi yang akan dilakukan. 
Dasar Teori 
Struktur data merupakan salah satu konsep fundamental dalam ilmu komputer yang 
berfungsi sebagai cara untuk menyimpan dan mengorganisasi data agar dapat diakses 
dan dimodifikasi dengan efisien. Pada modul ini, fokus diberikan pada struktur data 
linear, seperti list, tuple, array dan linked list. Pemahaman tentang struktur data ini 
sangat penting dalam pengembangan program karena setiap jenis struktur memiliki 
kelebihan dan kekurangan yang memengaruhi efisiensi dan performa program. 
1. List dan Tuple dalam Python

<!-- page 4 -->
3 
 
a. List: 
List adalah struktur data linear yang bersifat dinamis, artinya elemen di dalamnya 
dapat diubah (mutable). List memungkinkan penambahan, penghapusan, dan 
pencarian elemen, menjadikannya cocok untuk data yang sering mengalami 
perubahan. Operasi seperti append(), remove(), dan index() digunakan 
untuk memanipulasi data dalam list. 
Contoh: Daftar belanja yang membutuhkan perubahan dinamis saat 
menambahkan atau menghapus item. 
b. Tuple: 
Tuple adalah struktur data yang bersifat immutable (tidak dapat diubah setelah 
didefinisikan). Tuple digunakan untuk menyimpan data yang sifatnya konstan, 
seperti nama dan harga produk dalam kasus ini. Pemilihan tuple mencegah 
modifikasi yang tidak diinginkan dan meningkatkan efisiensi karena tuple diakses 
lebih cepat dibandingkan list. 
c. Penggunaan JSON: 
JSON (JavaScript Object Notation) adalah format penyimpanan data yang ringan 
dan mudah dibaca. Dalam studi kasus 1, JSON digunakan untuk menyimpan daftar 
belanja agar data tetap tersimpan meskipun program ditutup. Hal ini relevan 
dengan kompetensi untuk memahami bagaimana menyimpan dan mengelola data 
secara persisten menggunakan struktur data yang tepat. 
2. Array dan Linked List 
a. Array: 
Array adalah struktur data linear yang terdiri dari elemen dengan tipe data yang 
sama, disimpan dalam lokasi memori bersebelahan. Operasi pada array, seperti 
akses dan pencarian, dapat dilakukan dengan cepat karena sifat index-based. 
Namun, array memiliki keterbatasan dalam hal fleksibilitas, terutama untuk 
penambahan dan penghapusan elemen di tengah atau awal karena memerlukan 
penggeseran elemen. 
Contoh: Implementasi sistem antrian sederhana menggunakan array untuk situasi 
di mana ukuran data relatif tetap. 
b. Linked List: 
Linked list adalah struktur data yang terdiri dari node-node yang saling 
terhubung. Setiap node berisi data dan pointer yang mengarah ke node 
berikutnya. Linked list lebih fleksibel daripada array karena memungkinkan 
penambahan dan penghapusan elemen tanpa perlu menggeser elemen lainnya. 
Namun, linked list memiliki overhead tambahan dalam hal memori dan waktu 
akses karena harus mengikuti pointer untuk menemukan elemen.

<!-- page 5 -->
4 
 
Contoh: Antrian yang membutuhkan perubahan ukuran secara dinamis 
menggunakan linked list. 
c. Perbandingan Efisiensi: 
Salah satu kompetensi yang ingin dicapai adalah membandingkan efisiensi waktu 
eksekusi antara array dan linked list. Eksperimen sederhana dapat dilakukan 
dengan mengukur waktu eksekusi untuk operasi seperti penambahan dan 
pencarian pada kedua struktur data. 
d. Penggunaan XML: 
XML (eXtensible Markup Language) adalah format penyimpanan data yang 
terstruktur dan banyak digunakan untuk pertukaran data antar aplikasi. Pada 
studi kasus 2, mahasiswa akan menggunakan XML secara mandiri untuk 
menyimpan data antrian, sehingga mereka dapat memahami format 
penyimpanan selain JSON dan bagaimana mengolah data dari file XML dalam 
Python. 
3. Pemilihan Struktur Data yang Tepat 
Pemilihan struktur data sangat penting dalam pengembangan program yang efisien. 
Berikut adalah panduan untuk memilih struktur data berdasarkan kebutuhan 
operasional dan sifat data: 
a. Gunakan list jika data bersifat dinamis dan membutuhkan perubahan yang sering 
(misalnya, daftar belanja). 
b. Gunakan tuple jika data bersifat statis dan tidak perlu diubah (misalnya, nama 
dan harga produk).  
c. Gunakan array jika ukuran data diketahui dan tidak sering berubah (misalnya, 
antrian sederhana dengan batasan kapasitas). 
d. Gunakan linked list jika data sering berubah ukuran atau membutuhkan banyak 
penambahan dan penghapusan elemen secara dinamis. 
4. Keterkaitan dengan Syarat dan Standar Kompetensi 
a. Memahami konsep dasar struktur data linear: 
Melalui dua studi kasus ini, mahasiswa akan memahami bagaimana list, tuple, 
array, dan linked list bekerja, serta operasi dasar yang dapat dilakukan pada 
masing-masing struktur. 
b. Mengimplementasikan operasi dasar: 
Mahasiswa akan mempraktikkan penambahan, penghapusan, dan pencarian 
elemen menggunakan list dan array dalam konteks studi kasus yang diberikan. 
c. Membandingkan efisiensi operasi: 
Eksperimen dengan array dan linked list dalam sistem antrian akan membantu 
mahasiswa memahami perbedaan efisiensi waktu eksekusi kedua struktur data 
ini.

<!-- page 6 -->
5 
 
d. Memilih struktur data yang tepat: 
Mahasiswa diharapkan dapat memilih struktur data yang paling sesuai 
berdasarkan sifat data dan kebutuhan operasional dalam studi kasus yang 
diberikan. Misalnya, pemilihan tuple untuk data produk yang tidak berubah dan 
linked list untuk antrian dinamis. 
Dengan pemahaman ini, mahasiswa akan siap untuk merancang dan mengembangkan 
program dengan struktur data yang tepat, serta bekerja dengan file JSON dan XML 
sebagai media penyimpanan data dalam aplikasi mereka. 
Praktikum Tertuntun - Studi Kasus 1: Pengelolaan Daftar Belanja 
Tahap Persiapan 
Pada tahap ini, persiapkan hal-hal berikut: 
1. Python: Pastikan Python sudah terinstal di komputer. 
2. Editor Kode: Gunakan editor seperti Visual Studio Code, PyCharm, atau Jupyter 
Notebook. 
3. Instalasi Library Tambahan (Opsional): Jika belum ada, instal library JSON (bawaan 
Python).  
 
pip install json 
 
4. Pemahaman Kasus: 
a. Data dinamis seperti daftar belanja akan dikelola menggunakan list. 
b. Informasi produk (nama dan harga) yang tidak berubah akan dikelola menggunakan 
tuple. 
c. Data akan disimpan dan dimuat dari file JSON agar persisten. 
Langkah-Langkah Algoritma 
1. Buat menu utama untuk memilih operasi (Tambah, Hapus, Cari, Tampilkan, dan 
Simpan Daftar). 
2. Tambah item ke daftar belanja: 
a. Masukkan nama dan harga produk. 
b. Simpan informasi produk dalam bentuk tuple. 
c. Tambahkan tuple tersebut ke list daftar belanja. 
3. Hapus item dari daftar berdasarkan nama produk. 
4. Cari item dalam daftar berdasarkan nama produk dan tampilkan hasilnya. 
5. Simpan daftar belanja ke dalam file JSON. 
6. Muat daftar belanja dari file JSON saat program dijalankan.

<!-- page 7 -->
6 
 
Decomposisi Kasus 1 Menjadi Unit Fungsi dan Variabel 
Menggunakan paradigma pemrograman terstruktur, kita memecah kasus ini menjadi 
unit-unit fungsi dan variabel sebagai berikut: 
1. Unit Fungsi: 
a. tambah_item() – Menambahkan item ke dalam list. 
b. hapus_item(nama_produk) – Menghapus item berdasarkan nama. 
c. cari_item(nama_produk) – Mencari dan menampilkan item. 
d. tampilkan_daftar() – Menampilkan semua item dalam daftar. 
e. simpan_ke_json(filename) – Menyimpan daftar ke file JSON. 
f. muat_dari_json(filename) – Memuat daftar dari file JSON. 
2. Unit Variabel: 
a. daftar_belanja : List yang menyimpan semua item belanja. 
b. Filename : Nama file JSON untuk penyimpanan data. 
Struktur Directory dan File 
/project-belanja/ 
│ 
├── daftar_belanja.json   # File JSON untuk menyimpan data belanja 
├── main.py               # Program utama 
└── README.md             # Dokumentasi singkat (opsional) 
  
Rancangan Struktur JSON 
Struktur data JSON akan berbentuk list dari dictionary. Setiap produk dalam daftar akan 
disimpan sebagai dictionary dengan dua kunci: nama dan harga. 
[ 
    {"nama": "Sabun", "harga": 5000}, 
    {"nama": "Shampoo", "harga": 20000}, 
    {"nama": "Minyak Goreng", "harga": 30000} 
] 
  
Implementasi Tiap Unit dengan Bahasa Python 
1. tambah_item() – Menambahkan item ke dalam list 
def tambah_item(daftar): 
    nama = input("Masukkan nama produk: ") 
    harga = int(input("Masukkan harga produk: ")) 
    produk = (nama, harga) 
    daftar.append(produk) 
    print(f"{nama} berhasil ditambahkan ke daftar.") 
 
2. hapus_item() – Menghapus item berdasarkan nama 
def hapus_item(daftar, nama_produk):

<!-- page 8 -->
7 
 
    for produk in daftar: 
        if produk[0] == nama_produk: 
            daftar.remove(produk) 
            print(f"{nama_produk} berhasil dihapus.") 
            return 
    print(f"{nama_produk} tidak ditemukan.") 
  
  
  
3. cari_item() – Mencari dan menampilkan item berdasarkan nama 
def cari_item(daftar, nama_produk): 
    for produk in daftar: 
        if produk[0] == nama_produk: 
            print(f"Produk ditemukan: {produk[0]} - Rp{produk[1]}") 
            return 
    print(f"{nama_produk} tidak ditemukan.") 
  
 
  
4. tampilkan_daftar() – Menampilkan semua item dalam daftar 
def tampilkan_daftar(daftar): 
    if not daftar: 
        print("Daftar belanja kosong.") 
    else: 
        print("Daftar Belanja:") 
        for produk in daftar: 
            print(f"- {produk[0]}: Rp{produk[1]}") 
 
  
5. simpan_ke_json() – Menyimpan daftar ke dalam file JSON 
import json 
  
def simpan_ke_json(daftar, filename='daftar_belanja.json'): 
    with open(filename, 'w') as f: 
        json.dump([{'nama': p[0], 'harga': p[1]} for p in daftar], f) 
    print("Data berhasil disimpan ke JSON.") 
  
  
6. muat_dari_json() – Memuat daftar dari file JSON 
def muat_dari_json(filename='daftar_belanja.json'): 
    try: 
        with open(filename, 'r') as f: 
            data = json.load(f) 
            return [(p['nama'], p['harga']) for p in data] 
    except FileNotFoundError: 
        print("File JSON tidak ditemukan. Membuat daftar kosong.") 
        return []

<!-- page 9 -->
8 
 
Integrasi Program 
Berikut adalah integrasi dari semua fungsi ke dalam program utama di main.py.  
import json 
def tambah_item(daftar): 
    nama = input("Masukkan nama produk: ") 
    harga = int(input("Masukkan harga produk: ")) 
    produk = (nama, harga) 
    daftar.append(produk) 
    print(f"{nama} berhasil ditambahkan ke daftar.") 
  
def hapus_item(daftar, nama_produk): 
    for produk in daftar: 
        if produk[0] == nama_produk: 
            daftar.remove(produk) 
            print(f"{nama_produk} berhasil dihapus.") 
            return 
    print(f"{nama_produk} tidak ditemukan.") 
  
def cari_item(daftar, nama_produk): 
    for produk in daftar: 
        if produk[0] == nama_produk: 
            print(f"Produk ditemukan: {produk[0]} - Rp{produk[1]}") 
            return 
    print(f"{nama_produk} tidak ditemukan.") 
  
def tampilkan_daftar(daftar): 
    if not daftar: 
        print("Daftar belanja kosong.") 
    else: 
        print("Daftar Belanja:") 
        for produk in daftar: 
            print(f"- {produk[0]}: Rp{produk[1]}") 
  
def simpan_ke_json(daftar, filename='daftar_belanja.json'): 
    with open(filename, 'w') as f: 
        json.dump([{'nama': p[0], 'harga': p[1]} for p in daftar], f) 
    print("Data berhasil disimpan ke JSON.") 
  
def muat_dari_json(filename='daftar_belanja.json'): 
    try: 
        with open(filename, 'r') as f: 
            data = json.load(f) 
            return [(p['nama'], p['harga']) for p in data] 
    except FileNotFoundError: 
        print("File JSON tidak ditemukan. Membuat daftar kosong.") 
        return [] 
  
def main(): 
    daftar_belanja = muat_dari_json() 
    while True: 
        print("\nMenu:") 
        print("1. Tambah Item") 
        print("2. Hapus Item") 
        print("3. Cari Item") 
        print("4. Tampilkan Daftar") 
        print("5. Simpan dan Keluar") 
        pilihan = input("Pilih opsi: ") 
  
        if pilihan == '1': 
            tambah_item(daftar_belanja)

<!-- page 10 -->
9 
 
        elif pilihan == '2': 
            nama = input("Masukkan nama produk yang akan dihapus: ") 
            hapus_item(daftar_belanja, nama) 
        elif pilihan == '3': 
            nama = input("Masukkan nama produk yang dicari: ") 
            cari_item(daftar_belanja, nama) 
        elif pilihan == '4': 
            tampilkan_daftar(daftar_belanja) 
        elif pilihan == '5': 
            simpan_ke_json(daftar_belanja) 
            print("Terima kasih telah menggunakan program ini.") 
            break 
        else: 
            print("Opsi tidak valid.") 
  
if __name__ == "__main__": 
    main() 
  
  
  
Code Program Lengkap 
Salin kode di atas ke dalam file main.py dan jalankan program melalui terminal atau 
editor. Pastikan file daftar_belanja.json berada di direktori yang sama dengan program. 
Praktikum Mandiri – Studi Kasus 2: Implementasi Sistem Antrian 
Menggunakan Array dan Linked List 
Langkah-Langkah Algoritma 
1. Inisialisasi Antrian: Buat antrian kosong menggunakan array dan linked list. 
2. Tampilkan Menu: Berikan opsi kepada pengguna untuk menambah, menghapus, 
menampilkan elemen, atau keluar. 
3. Operasi Dasar pada Antrian: 
a. Tambah Elemen (enqueue): Tambahkan elemen ke belakang antrian. 
b. Hapus Elemen (dequeue): Hapus elemen dari depan antrian. 
c. Tampilkan Antrian: Tampilkan semua elemen dalam antrian. 
4. Implementasi Ganda: Buat fungsi-fungsi yang sama untuk kedua struktur data (array 
dan linked list). 
5. Rancang Struktur XML untuk menyimpan dan memuat data antrian dari file. 
6. Perbandingan Efisiensi: Catat waktu eksekusi operasi pada kedua struktur dan 
bandingkan hasilnya. 
Decomposisi Kasus 2 Menjadi Unit Fungsi dan Variabel 
Berikut adalah pemecahan kasus ini menjadi unit fungsi dan variabel dengan 
menggunakan paradigma pemrograman terstruktur. 
1. Unit Fungsi untuk Antrian dengan Array:

<!-- page 11 -->
10 
 
a. enqueue_array(queue, elemen) – Menambahkan elemen ke belakang 
array. 
b. dequeue_array(queue) – Menghapus elemen dari depan array. 
c. tampilkan_array(queue) – Menampilkan semua elemen dalam array. 
2. Unit Fungsi untuk Antrian dengan Linked List: 
a. enqueue_linked_list(head, elemen) – Menambahkan elemen ke 
belakang linked list. 
b. dequeue_linked_list(head) – Menghapus elemen dari depan linked list. 
c. tampilkan_linked_list(head) – Menampilkan semua elemen dalam linked 
list. 
3. Unit Variabel: 
a. queue_array: List Python yang digunakan sebagai array. 
b. head_linked_list: Node pertama dalam linked list. 
c. filename: Nama file XML untuk menyimpan data. 
Rancangan Struktur XML 
Struktur XML untuk menyimpan data antrian akan berisi beberapa elemen <item> di 
dalam elemen <queue>. Setiap item merepresentasikan elemen dalam antrian. 
Contoh Struktur XML: 
<queue> 
    <item>10</item> 
    <item>20</item> 
    <item>30</item> 
</queue> 
   
Berikut adalah penjelasan format XML: 
1. <queue>: Elemen root yang menampung semua elemen antrian. 
2. <item>: Elemen yang menyimpan nilai tiap elemen dalam antrian. 
3. Saat memuat atau menyimpan data, program akan membaca atau menulis elemen 
<item> secara berurutan. 
Implementasi XML dalam Program Python: 
1. Gunakan modul xml.etree.ElementTree untuk memproses XML. 
2. Contoh kode penyimpanan: Setiap elemen antrian akan disimpan dalam elemen 
<item> baru di dalam <queue>. 
3. Contoh kode pemuatan: Saat memuat XML, setiap <item> akan dimasukkan 
kembali ke dalam antrian.

<!-- page 12 -->
11 
 
Bagian berikutnya akan memuat implementasi tiap unit fungsi dengan Python, lengkap 
dengan proses pemuatan dan penyimpanan XML.
