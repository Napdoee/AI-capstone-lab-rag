---
source: moodle-prac.labsi.web.id/course-45/modul-5-file-Modul_205.pdf
type: modul
course_id: 45
title: modul-5-file-Modul_205
pages: 8
---

# modul-5-file-Modul_205

<!-- page 1 -->
43 
 
 
 
 
 
 
 
 
 
 
Modul Praktikum 5: Modularisasi Program dengan Fungsi 
dan Pengaturan Akses 
Deskripsi Pertemuan 
Pada pertemuan praktikum ini, mahasiswa akan mempelajari dan menerapkan 
konsep 
subrutin, 
metode, 
atau 
fungsi 
dalam 
pemrograman 
untuk 
merepresentasikan proses secara modular dan terstruktur. Mahasiswa akan dilatih 
untuk menulis fungsi dengan penamaan yang sesuai, efisien, dan mudah dipahami, 
guna meningkatkan keterbacaan serta pemeliharaan kode. Selain itu, mahasiswa 
juga akan diperkenalkan dengan penggunaan kata kunci khusus seperti private, 
public, static, dan lainnya, untuk mengatur visibilitas, persistensi, dan ruang 
lingkup fungsi dalam program. Melalui studi kasus sederhana, mahasiswa akan 
menerapkan konsep enkapsulasi dan manajemen akses fungsi dalam konteks yang 
relevan. Diharapkan setelah praktikum, mahasiswa mampu merancang program

<!-- page 2 -->
44 
 
yang modular, reusable, serta sesuai dengan prinsip pemrograman berorientasi 
objek atau prosedural yang baik. 
Syarat Kompetensi 
Mahasiswa diharapkan: 
1. Mahasiswa mampu memahami dan menjelaskan konsep dasar aljabar 
fungsi dalam matematika. 
2. Mahasiswa mampu menerapkan prinsip modularitas dalam pemrograman 
untuk mengelola kompleksitas program. 
3. Mahasiswa mampu mendefinisikan subrutin/metode/fungsi dalam 
program. 
4. Mahasiswa mampu mendefinisikan subrutin/metode/fungsi dengan 
parameter sebagai argumen. 
5. Mahasiswa mampu menentukan dan mengembalikan nilai dari suatu 
subrutin/metode/fungsi. 
6. Mahasiswa mampu menggunakan (memanggil) subrutin/metode/fungsi 
dari bagian lain dalam kode program. 
 
Standar Kompetensi 
Setelah mengikuti praktikum ini, mahasiswa diharapkan mampu: 
1. Mahasiswa mampu menerapkan subrutin, metode, atau fungsi yang diberi 
nama dengan baik untuk merepresentasikan proses atau hasil sebagai 
tindakan atau perilaku. 
2. Mahasiswa mampu menggunakan kata kunci khusus dalam bahasa 
pemrograman untuk memodifikasi ketersediaan, persistensi, atau visibilitas 
dari subrutin, metode, atau fungsi. 
 
Dasar Teori 
1. Dalam pemrograman, subrutin, metode, atau fungsi adalah blok kode yang 
dirancang untuk menjalankan tugas tertentu dan dapat dipanggil berkali-
kali dalam program. Konsep ini penting untuk meningkatkan modularitas, 
keterbacaan, serta memudahkan pemeliharaan program. Fungsi yang 
diberi nama dengan baik mencerminkan tindakan atau hasil yang dicapai 
oleh fungsi tersebut, sehingga memudahkan programmer lain (dan diri

<!-- page 3 -->
45 
 
sendiri di masa depan) untuk memahami maksud dan kegunaan fungsi 
tanpa harus membaca seluruh implementasinya. 
2. Penamaan fungsi yang baik harus mengikuti prinsip: jelas, deskriptif, dan 
konsisten. Misalnya, gunakan kata kerja untuk fungsi yang melakukan aksi 
(calculateTotal(), sendEmail()), dan gunakan nama yang mencerminkan 
hasil jika fungsi mengembalikan nilai (getUserName(), fetchData()). 
3. Fungsi adalah blok kode terpisah yang menerima input, memprosesnya, 
dan mengembalikan hasil (opsional). 
4. Tujuannya: menghindari pengulangan kode (DRY: Don’t Repeat Yourself), 
meningkatkan 
keterbacaan, 
dan 
memudahkan 
debugging 
serta 
pengembangan. 
5. Struktur Dasar Fungsi (Contoh dalam Python):  
 
def greet(name): 
    print(f"Hello, {name}!") 
 
a. def menunjukkan deklarasi fungsi. 
b. greet adalah nama fungsi – cukup jelas bahwa fungsinya memberi 
salam. 
c. name adalah parameter yang akan diproses. 
6. Praktik Penamaan yang Baik: 
 
 
 
Tujuan Fungsi 
Penamaan Buruk 
Penamaan Baik 
Mengirim email 
email1() 
send_email() 
Menghitung diskon 
disc() 
calculate_discount() 
Mencetak data 
a() 
print_data() 
 
Penggunaan Kata Kunci Visibilitas: 
1. Dalam pemrograman, kata kunci khusus digunakan untuk mengatur 
bagaimana fungsi, metode, atau subrutin dapat diakses dan disimpan 
selama eksekusi program. Hal ini mencakup: 
a. 
Visibilitas (Access Control) – menentukan siapa (bagian mana dari 
kode) yang dapat mengakses metode atau fungsi. 
b. 
Persistensi (Storage Duration) – menentukan apakah data atau fungsi 
tetap tersedia selama program berjalan atau hanya sementara.

<!-- page 4 -->
46 
 
c. 
Ketersediaan (Scope) – menentukan ruang lingkup (lokal/global) dari 
suatu metode atau fungsi. 
2. Bahasa pemrograman menyediakan modifier keywords seperti public, 
private, protected, static, dan final (dalam Java) atau static, global, dan 
nonlocal (dalam Python) untuk tujuan ini. 
3. Modifier untuk Visibilitas 
Digunakan dalam bahasa berorientasi objek seperti Java, C++, atau C#. 
Contoh dalam Java: 
 
public class Calculator { 
    private int memory; // hanya bisa diakses dalam class ini 
 
    public int add(int a, int b) { 
        return a + b; // bisa diakses dari luar class 
    } 
 
    protected void clearMemory() { 
        memory = 0; // bisa diakses oleh subclass 
    } 
} 
 
a. private → hanya bisa diakses dalam kelas itu sendiri. 
b. public → bisa diakses dari mana saja. 
c. protected → bisa diakses oleh subclass atau class dalam paket yang 
sama. 
4. Modifier untuk Persistensi dan Ketersediaan 
Contoh dalam Python: 
 
def counter(): 
    count = 0  # variabel lokal, tidak persist 
    count += 1 
    return count 
 
print(counter())  # Selalu cetak 1 
 
 
Untuk mempertahankan nilai:

<!-- page 5 -->
def persistent_counter():
 
persistent_counter.count += 1
 
print(persistent_counter()) # 1
print(persistent_counter()) # 2
 
Kata Kunci
 
 
 
Java, C++
 
 
Java, C++
 
 
Java, C++
 
 
Java, C
 
milik
 
 
Java
 
 
Python
 
variabel
 
 
Python
 
 
dari enclosing scope
Langkah-langkah – Kasus 1: Program menghitung dan mencetak
luas persegi panjang
 
def get_dimensions():
 
return length, width

<!-- page 6 -->
48 
 
 
def display_area(area): 
    print(f"Luas persegi panjang adalah: {area}") 
 
# Program utama 
p, l = get_dimensions() 
luas = calculate_area(p, l) 
display_area(luas) 
 
 
Dengan pembagian ke dalam fungsi: 
a. Kode menjadi lebih rapi dan terstruktur 
b. Setiap fungsi punya tanggung jawab spesifik 
 
2. Simulasi Visibilitas Python: 
 
# Public function 
def greet_user(name): 
    _log_access(name)  # memanggil fungsi 'protected-like' 
    print(f"Hello, {name}!") 
 
# Protected-like function (konvensi: awalan _) 
def _log_access(name): 
    print(f"[LOG] User accessed: {name}") 
 
# Private-like function (fungsi dalam fungsi lain, tidak bisa diakses dari luar) 
def run_secret_process(): 
    def __internal_step(): 
        print("Running internal step...") 
 
    print("Starting secret process...") 
    __internal_step() 
 
# Program utama 
greet_user("Andi") 
run_secret_process() 
 
# Akses langsung ke fungsi "private" akan error: 
# __internal_step()  ❌ tidak bisa dipanggil di sini

<!-- page 7 -->
Python memang mengandalkan konvensi dan struktur untuk mengatur visibilitas,
bukan keyword eksplisit sepert
di Java/C++. Tapi tetap powerful untuk
pengelolaan kode yang rapi dan aman.
 
 
1. Tanpa garis bawah (public)
 
 
keteraturan dan maksud desain program. layar dan latar belakang jam:
 
class User:
 
self.username = username
# public at ribute
 
self.__password = password
# private-like at ribute
 
return self._status
 
return self.__password == input_password

<!-- page 8 -->
50
 
 
print("Password has been reset.")
 
user1 = User("alice", "secret123")
 
# print(user1.__password)
# ❌Error: At ributeError
 
 
print(user1._User__password)
# 👀Akses paksa ke private
user1.request_password_reset()
# Gunakan method resmi
