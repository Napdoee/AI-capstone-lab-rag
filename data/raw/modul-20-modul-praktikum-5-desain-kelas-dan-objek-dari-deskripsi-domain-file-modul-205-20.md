---
source: moodle-prac.labsi.web.id/course-20/modul-praktikum-5-desain-kelas-dan-objek-dari-deskripsi-domain-file-Modul_205_20Praktikum_20Struktur_20Data.pdf
type: modul
course_id: 20
title: modul-praktikum-5-desain-kelas-dan-objek-dari-deskripsi-domain-file-Modul_205_20Praktikum_20Struktur_20Data
pages: 11
---

# modul-praktikum-5-desain-kelas-dan-objek-dari-deskripsi-domain-file-Modul_205_20Praktikum_20Struktur_20Data

<!-- page 1 -->
1

<!-- page 2 -->
1 
 
 
Modul Praktikum 5 : Desain Kelas dan 
Objek dari Deskripsi Domain 
Deskripsi Pertemuan 
Kasus 1: Sistem Perpustakaan 
Deskripsi: Buatlah kelas Book yang merepresentasikan buku di perpustakaan, dengan 
atribut seperti judul, penulis, ISBN, dan status peminjaman. Tambahkan metode untuk 
meminjam dan mengembalikan buku. 
Kasus 2: Manajemen Mahasiswa 
Deskripsi: Desain kelas Student dengan atribut seperti nama, NIM, program studi, dan 
daftar nilai. Sertakan metode untuk menambahkan nilai baru dan menghitung rata-rata 
nilai. 
Syarat Kompetensi 
1. Memahami Konsep Pemrograman Berorientasi Objek (OOP): Peserta harus memiliki 
pemahaman dasar tentang konsep-konsep kunci dalam OOP, seperti kelas, objek, 
atribut, metode, enkapsulasi, pewarisan dan polimorfisme. 
2. Menguasai Sintaks Bahasa Pemrograman: Peserta harus menguasai sintaks dasar 
bahasa pemrograman yang akan digunakan dalam praktikum (misal: Java, Python, 
C++). Termasuk di dalamnya cara mendeklarasikan kelas, membuat objek, 
mendefinisikan atribut dan metode. 
3. Mampu Menganalisis Masalah: Peserta harus mampu menganalisis suatu masalah 
atau studi kasus ke dalam komponen-komponen yang lebih kecil (objek) dan 
mengidentifikasi hubungan antar objek tersebut.

<!-- page 3 -->
2 
 
4. Mampu Merancang Kelas: Peserta harus mampu merancang kelas yang sesuai 
dengan kebutuhan masalah, termasuk menentukan atribut dan metode yang 
relevan. 
5. Mampu Menulis Kode Program: Peserta harus mampu menulis kode program untuk 
mengimplementasikan kelas dan objek yang telah dirancang. 
6. Mampu Melakukan Debugging: Peserta harus mampu mengidentifikasi dan 
memperbaiki kesalahan dalam kode program. 
Standar Kompetensi 
Rancang objek dan kelas dari deskripsi domain. 
Dasar Teori 
Pemrograman berbasis objek (OOP) adalah paradigma pemrograman yang berfokus pada 
penggunaan objek sebagai unit dasar dalam mengorganisasi dan membangun program. 
Objek adalah representasi nyata dari entitas dalam dunia nyata atau konsep abstrak, yang 
terdiri dari data (atribut) dan fungsi (metode) yang mengoperasikan data tersebut. Desain 
kelas adalah proses mendefinisikan struktur dari objek-objek ini melalui kelas-kelas yang 
mencakup atribut dan metode sesuai dengan deskripsi domain. 
Konsep Dasar Objek dan Kelas 
1. Kelas adalah blueprint atau cetak biru untuk menciptakan objek. Sebuah kelas 
mendefinisikan atribut (variabel) yang menyimpan data dan metode (fungsi) yang 
mengoperasikan data tersebut. Setiap objek yang dibuat dari kelas disebut instance 
dari kelas tersebut. 
2. Objek adalah instance dari kelas. Objek menyimpan data di dalam atributnya dan 
dapat melakukan operasi melalui metode yang telah ditentukan di dalam kelas. 
Dalam studi kasus Sistem Perpustakaan, kita akan mendesain kelas Book yang 
mencerminkan entitas buku di perpustakaan. Kelas ini akan memiliki atribut seperti judul, 
penulis, ISBN, dan status peminjaman. Metode yang terkait adalah meminjam dan 
mengembalikan buku. 
Sementara dalam studi kasus Manajemen Mahasiswa, kelas Student dirancang untuk 
merepresentasikan data mahasiswa dengan atribut seperti nama, NIM, program studi 
dan daftar nilai. Metode yang digunakan akan mencakup menambahkan nilai baru dan 
menghitung rata-rata nilai. 
Atribut dan Metode 
1. Atribut adalah variabel yang menyimpan data atau informasi yang terkait dengan 
objek. Dalam OOP, atribut sering disebut sebagai properti. 
2. Metode adalah fungsi yang ditetapkan dalam kelas dan digunakan untuk 
mengoperasikan atribut dari objek. Metode ini memungkinkan objek untuk 
berinteraksi dengan data internalnya atau dengan objek lain.

<!-- page 4 -->
3 
 
Sebagai contoh: 
a. Pada kelas Book, atribut seperti judul dan penulis menyimpan informasi buku, 
sementara metode seperti pinjam() dan kembalikan() akan mengubah status 
peminjaman buku. 
b. Pada kelas Student, atribut seperti nama dan daftar nilai menyimpan data tentang 
mahasiswa, sedangkan metode tambah_nilai() akan menambahkan nilai baru 
dan hitung_rata_rata() akan menghitung rata-rata nilai mahasiswa. 
Prinsip Encapsulation 
Encapsulation atau enkapsulasi adalah prinsip dalam OOP yang memastikan bahwa akses 
ke atribut dan metode dalam suatu kelas dikontrol. Atribut biasanya disembunyikan dari 
luar kelas dan hanya dapat diakses melalui metode tertentu (getter dan setter). Hal ini 
memastikan data dalam objek tetap aman dan tidak diubah sembarangan. 
Dalam konteks Sistem Perpustakaan, atribut status peminjaman mungkin harus 
dilindungi, sehingga hanya dapat diakses atau diubah melalui metode pinjam() dan 
kembalikan(). 
Prinsip Abstraction 
Abstraction adalah proses menyembunyikan detail implementasi dan hanya 
menampilkan esensi dari suatu konsep. Dalam kasus ini, detail internal tentang 
bagaimana status peminjaman buku diubah dapat disembunyikan dari pengguna, yang 
hanya perlu memanggil metode pinjam() dan kembalikan(). 
Pewarisan (Inheritance) dan Polimorfisme (Polymorphism) 
Dalam desain sistem yang lebih kompleks, kelas dapat diwarisi (inheritance) dari kelas 
lain, di mana subclass dapat mewarisi atribut dan metode dari superclass. Namun, dalam 
studi kasus ini, kita berfokus pada desain kelas dasar tanpa pewarisan. 
Penerapan dalam Studi Kasus 
1. Pada kasus Sistem Perpustakaan, kelas Book harus mampu menangani informasi 
tentang buku serta status peminjamannya. Metode yang digunakan seperti 
pinjam() dan kembalikan() memastikan bahwa peminjam dapat meminjam dan 
mengembalikan buku dengan benar. 
2. Pada kasus Manajemen Mahasiswa, kelas Student harus dapat menangani atribut 
seperti nama, NIM, dan program studi, serta mampu menyimpan dan memanipulasi 
daftar nilai. Metode tambah_nilai() digunakan untuk menambahkan nilai baru ke 
daftar, sedangkan hitung_rata_rata() digunakan untuk menghitung rata-rata 
dari daftar nilai tersebut. 
Melalui kedua studi kasus ini, mahasiswa akan belajar bagaimana mendesain kelas dan 
objek berdasarkan deskripsi domain, mengimplementasikan atribut dan metode yang 
sesuai, serta memahami prinsip-prinsip dasar dalam OOP.

<!-- page 5 -->
4 
 
Praktikum Tertuntun - Studi Kasus 1: Sistem Perpustakaan 
Tahap Persiapan 
Pada tahap ini, persiapkan hal-hal berikut: 
1. Python: Pastikan Python sudah terinstal di komputer. 
2. Editor Kode: Gunakan editor seperti Visual Studio Code, PyCharm, atau Jupyter 
Notebook. 
3. Instalasi Library Tambahan (Opsional): Jika belum ada, instal library JSON (bawaan 
Python).  
 
pip install json 
 
Pemahaman Kasus: 
Sebelum memulai praktikum, mahasiswa diharapkan sudah memahami konsep dasar dari 
pemrograman berbasis objek (OOP), khususnya terkait dengan pembuatan kelas, objek, 
atribut, metode, dan file I/O (input/output) dalam Java. Praktikum ini bertujuan untuk 
mendesain kelas dan objek dari deskripsi domain, dengan fokus pada Sistem 
Perpustakaan. Data buku akan disimpan dalam file database berformat JSON untuk 
menjaga persistensi data. 
Langkah-Langkah Algoritma 
1. Baca Database JSON: Program membaca file JSON yang berisi data buku dari sistem 
perpustakaan. 
2. Tampilkan Daftar Buku: Setelah data di-load, program menampilkan daftar buku 
yang tersedia beserta status peminjamannya. 
3. Pinjam Buku: Program memungkinkan pengguna untuk meminjam buku dengan 
mengubah status peminjaman di file JSON. 
4. Kembalikan Buku: Program juga menyediakan opsi untuk mengembalikan buku, 
mengubah status peminjaman menjadi "tersedia". 
5. Simpan Perubahan: Setelah operasi meminjam atau mengembalikan buku, data di-
update dan disimpan kembali ke file JSON. 
6. Tutup Program: Setelah operasi selesai, program ditutup dengan menyimpan semua 
perubahan pada file JSON. 
Decomposisi Kasus 1 melalui Pendekatan Analisis dan Desain Berbasis Objek (OOP) 
1. Kelas Book: Kelas ini akan memiliki atribut seperti title (judul), author (penulis), 
ISBN, dan isBorrowed (status peminjaman). Metode yang akan digunakan adalah

<!-- page 6 -->
5 
 
borrowBook() 
untuk 
meminjam 
buku 
dan 
returnBook() 
untuk 
mengembalikannya. 
2. Atribut Kelas Book: 
a. title: String, judul buku 
b. author: String, penulis buku 
c. ISBN: String, kode identifikasi unik 
d. isBorrowed: boolean, status apakah buku sedang dipinjam atau tidak 
3. Metode Kelas Book: 
a. borrowBook(): Mengubah status isBorrowed menjadi true 
b. returnBook(): Mengubah status isBorrowed menjadi false 
4. Kelas LibraryManager: Kelas ini berfungsi untuk mengelola semua buku yang 
tersedia di perpustakaan. Metode utama adalah loadBooks(), saveBooks(), 
displayBooks(), borrowBook(), dan returnBook(). 
Struktur Directory dan File 
/SistemPerpustakaan 
    |-- Main.java 
    |-- Book.java 
    |-- LibraryManager.java 
    |-- books.json  
Rancangan Struktur JSON 
Format file books.json akan berisi daftar buku dalam bentuk JSON: 
[ 
  { 
    "title": "Pemrograman Java", 
    "author": "John Doe", 
    "ISBN": "978-1234567890", 
    "isBorrowed": false 
  }, 
  { 
    "title": "Algoritma dan Struktur Data", 
    "author": "Jane Smith", 
    "ISBN": "978-0987654321", 
    "isBorrowed": true 
  } 
]  
Implementasi Tiap Unit dengan Bahasa Python 
1. Kelas Book.java 
import org.json.JSONObject;

<!-- page 7 -->
6 
 
public class Book { 
    private String title; 
    private String author; 
    private String ISBN; 
    private boolean isBorrowed; 
  
    public Book(String title, String author, String ISBN, boolean isBorrowed) { 
        this.title = title; 
        this.author = author; 
        this.ISBN = ISBN; 
        this.isBorrowed = isBorrowed; 
    } 
  
    public String getTitle() { return title; } 
    public String getAuthor() { return author; } 
    public String getISBN() { return ISBN; } 
    public boolean isBorrowed() { return isBorrowed; } 
  
    public void borrowBook() { this.isBorrowed = true; } 
    public void returnBook() { this.isBorrowed = false; } 
  
    // Convert to JSON Object 
    public JSONObject toJSONObject() { 
        JSONObject obj = new JSONObject(); 
        obj.put("title", title); 
        obj.put("author", author); 
        obj.put("ISBN", ISBN); 
        obj.put("isBorrowed", isBorrowed); 
        return obj; 
    } 
  
    // Create Book from JSON Object 
    public static Book fromJSONObject(JSONObject obj) { 
        return new Book( 
            obj.getString("title"), 
            obj.getString("author"), 
            obj.getString("ISBN"), 
            obj.getBoolean("isBorrowed") 
        ); 
    } 
} 
 
2. Kelas LibraryManager.java 
import org.json.JSONArray; 
import org.json.JSONObject; 
import java.nio.file.*; 
import java.util.*; 
  
public class LibraryManager { 
    private List<Book> books; 
  
    public LibraryManager() { 
        this.books = new ArrayList<>(); 
    } 
  
    // Load books from JSON file 
    public void loadBooks(String filename) throws Exception { 
        String content = new String(Files.readAllBytes(Paths.get(filename))); 
        JSONArray jsonArray = new JSONArray(content); 
        for (int i = 0; i < jsonArray.length(); i++) { 
            JSONObject jsonBook = jsonArray.getJSONObject(i); 
            books.add(Book.fromJSONObject(jsonBook));

<!-- page 8 -->
7 
 
        } 
    } 
  
    // Save books to JSON file 
    public void saveBooks(String filename) throws Exception { 
        JSONArray jsonArray = new JSONArray(); 
        for (Book book : books) { 
            jsonArray.put(book.toJSONObject()); 
        } 
        Files.write(Paths.get(filename), jsonArray.toString().getBytes()); 
    } 
  
    // Display all books 
    public void displayBooks() { 
        for (Book book : books) { 
            System.out.println(book.getTitle() + " by " + book.getAuthor() + " (ISBN: " + 
book.getISBN() + ")"); 
            System.out.println("Status: " + (book.isBorrowed() ? "Borrowed" : "Available")); 
        } 
    } 
  
    // Borrow a book by title 
    public void borrowBook(String title) { 
        for (Book book : books) { 
            if (book.getTitle().equalsIgnoreCase(title) && !book.isBorrowed()) { 
                book.borrowBook(); 
                System.out.println("You borrowed: " + book.getTitle()); 
                return; 
            } 
        } 
        System.out.println("Book is not available or already borrowed."); 
    } 
  
    // Return a book by title 
    public void returnBook(String title) { 
        for (Book book : books) { 
            if (book.getTitle().equalsIgnoreCase(title) && book.isBorrowed()) { 
                book.returnBook(); 
                System.out.println("You returned: " + book.getTitle()); 
                return; 
            } 
        } 
        System.out.println("Book is not borrowed."); 
    } 
} 
  
3. Kelas Main.java  
import java.util.Scanner; 
  
public class Main { 
    public static void main(String[] args) { 
        LibraryManager manager = new LibraryManager(); 
        Scanner scanner = new Scanner(System.in); 
  
        try { 
            manager.loadBooks("books.json"); 
  
            while (true) { 
                System.out.println("\n--- Sistem Perpustakaan ---"); 
                System.out.println("1. Lihat Daftar Buku"); 
                System.out.println("2. Pinjam Buku"); 
                System.out.println("3. Kembalikan Buku");

<!-- page 9 -->
8 
 
                System.out.println("4. Keluar"); 
                System.out.print("Pilih opsi: "); 
                int choice = scanner.nextInt(); 
                scanner.nextLine(); // Consume newline 
  
                if (choice == 1) { 
                    manager.displayBooks(); 
                } else if (choice == 2) { 
                    System.out.print("Masukkan judul buku yang ingin dipinjam: "); 
                    String title = scanner.nextLine(); 
                    manager.borrowBook(title); 
                } else if (choice == 3) { 
                    System.out.print("Masukkan judul buku yang ingin dikembalikan: "); 
                    String title = scanner.nextLine(); 
                    manager.returnBook(title); 
                } else if (choice == 4) { 
                    manager.saveBooks("books.json"); 
                    System.out.println("Data tersimpan. Keluar dari sistem..."); 
                    break; 
                } else { 
                    System.out.println("Opsi tidak valid."); 
                } 
            } 
        } catch (Exception e) { 
            e.printStackTrace(); 
        } 
  
        scanner.close(); 
    } 
Integrasi Program 
Semua bagian program ini terintegrasi dengan baik di dalam sistem perpustakaan. Data 
tentang buku disimpan di dalam file JSON dan diakses oleh LibraryManager, yang 
mengelola operasi peminjaman dan pengembalian buku. Kelas Main menyediakan 
antarmuka bagi pengguna untuk menjalankan fungsionalitas ini melalui interaksi berbasis 
terminal. 
Code Program Lengkap 
Kode lengkap sudah disajikan di atas, di mana setiap unit fungsional, seperti kelas Book, 
LibraryManager, dan Main, bekerja sama untuk membentuk aplikasi sistem 
perpustakaan berbasis OOP dengan data persisten yang disimpan dalam file JSON. 
Praktikum Mandiri – Studi Kasus 2: Manajemen Mahasiswa 
Langkah-Langkah Algoritma 
1. Baca Database XML: Program membaca file XML yang berisi daftar mahasiswa 
beserta nilai-nilai mereka. 
2. Tampilkan Daftar Mahasiswa: Setelah data di-load, program menampilkan daftar 
mahasiswa yang ada beserta informasi detail seperti nama, NIM, program studi, dan 
nilai-nilai yang sudah dimasukkan.

<!-- page 10 -->
9 
 
3. Tambahkan Nilai Baru: Program memungkinkan pengguna untuk menambahkan 
nilai baru ke dalam daftar nilai mahasiswa yang sudah ada. 
4. Hitung Rata-Rata Nilai: Program menghitung dan menampilkan rata-rata nilai dari 
setiap mahasiswa setelah nilai baru ditambahkan. 
5. Simpan Perubahan: Setelah operasi menambah nilai dan menghitung rata-rata, data 
diperbarui dan disimpan kembali ke file XML. 
6. Tutup Program: Setelah semua operasi selesai, program ditutup dengan menyimpan 
perubahan pada file XML. 
Decomposisi Kasus 2 melalui Pendekatan Analisis dan Desain Berbasis Objek (OOP) 
1. Kelas Student: Kelas ini akan merepresentasikan entitas mahasiswa dengan atribut 
seperti name (nama), NIM, programStudy, dan grades (daftar nilai). Kelas ini juga 
memiliki metode untuk menambah nilai baru dan menghitung rata-rata nilai. 
2. Atribut Kelas Student: 
a. name: String, nama mahasiswa 
b. NIM: String, Nomor Induk Mahasiswa 
c. programStudy: String, program studi mahasiswa 
d. grades: List<Integer>, daftar nilai mahasiswa 
3. Metode Kelas Student: 
a. addGrade(int grade): Menambahkan nilai baru ke dalam daftar nilai. 
b. calculateAverage(): Menghitung rata-rata dari nilai-nilai yang sudah 
dimasukkan. 
4. Kelas StudentManager: Kelas ini bertanggung jawab untuk mengelola daftar 
mahasiswa, termasuk memuat data dari file XML, menampilkan daftar mahasiswa, 
menambah nilai baru, dan menyimpan data yang diperbarui ke file XML. 
Rancangan Struktur XML 
Data tentang mahasiswa akan disimpan dalam file XML dengan struktur sebagai berikut: 
<students> 
  <student> 
    <name>Ali</name> 
    <NIM>123456789</NIM> 
    <programStudy>Teknik Informatika</programStudy> 
    <grades> 
      <grade>85</grade> 
      <grade>90</grade> 
    </grades> 
  </student> 
  <student> 
    <name>Aisyah</name> 
    <NIM>987654321</NIM> 
    <programStudy>Sistem Informasi</programStudy> 
    <grades> 
      <grade>75</grade> 
      <grade>80</grade>

<!-- page 11 -->
10 
 
    </grades> 
  </student> 
</students> 
  
Pada struktur ini: 
1. Elemen <students> adalah elemen root yang mencakup seluruh data mahasiswa. 
2. Setiap mahasiswa direpresentasikan oleh elemen <student>, yang berisi elemen anak 
<name>, <NIM>, <programStudy>, dan <grades>. 
3. Elemen <grades> menyimpan daftar nilai, yang diwakili oleh beberapa elemen 
<grade>. 
Struktur XML ini mendukung pengelolaan data yang terstruktur dan mudah untuk 
diproses oleh program.
