---
source: moodle-prac.labsi.web.id/course-20/modul-6-abstrak-dan-spesialisasi-file-Modul_206.pdf
type: modul
course_id: 20
title: modul-6-abstrak-dan-spesialisasi-file-Modul_206
pages: 8
---

# modul-6-abstrak-dan-spesialisasi-file-Modul_206

<!-- page 1 -->
51 
 
 
Modul Praktikum 6 : Abstrak dan 
Spesialisasi 
Deskripsi Pertemuan 
Kasus 1: Kendaraan 
Deskripsi: Buat kelas abstrak Vehicle dengan atribut seperti merk, model, dan kecepatan 
maksimal, serta metode abstrak move(). Kemudian buat kelas turunan Car dan Bicycle 
yang mengimplementasikan metode move() dengan cara yang spesifik. 
Kasus2 : Pegawai 
Deskripsi: Desain kelas abstrak Employee dengan atribut nama, jabatan, dan gaji. Buat 
kelas turunan FullTimeEmployee dan PartTimeEmployee yang memiliki metode untuk 
menghitung gaji berdasarkan status pekerjaan (penuh waktu atau paruh waktu). 
Syarat Kompetensi 
1. Pemahaman Mendalam tentang Konsep OOP: 
a. Kelas dan Objek: Memahami perbedaan antara kelas dan objek, serta hubungan 
antara keduanya. 
b. Enkapsulasi: Memahami konsep menyembunyikan detail implementasi dan hanya 
mengekspos fitur yang diperlukan. 
c. Pewarisan: Memahami konsep pewarisan (inheritance) untuk membuat kelas 
turunan dari kelas induk. 
d. Polimorfisme: Memahami konsep polimorfisme, yaitu kemampuan objek untuk 
mengambil banyak bentuk. 
2. Abstraksi: 
a. Kelas Abstrak: Memahami konsep kelas abstrak, yaitu kelas yang tidak dapat 
diinstansiasi dan berfungsi sebagai blueprint untuk kelas turunan.

<!-- page 2 -->
52 
 
b. Metode Abstrak: Memahami konsep metode abstrak, yaitu metode yang hanya 
dideklarasikan di kelas induk dan harus diimplementasikan oleh kelas turunan. 
3. Spesialisasi: 
a. Kelas Turunan: Memahami cara membuat kelas turunan dari kelas induk dan 
mewarisi atribut dan metode dari kelas induk. 
b. Overriding: Memahami konsep overriding, yaitu mendefinisikan ulang metode 
yang sudah ada di kelas induk. 
c. Overloading: Memahami konsep overloading, yaitu mendefinisikan beberapa 
metode dengan nama yang sama tetapi parameter yang berbeda. 
4. Analisis Desain: 
a. Identifikasi Hierarki Kelas: Mampu mengidentifikasi hubungan antara kelas-kelas 
dalam suatu sistem dan menentukan hierarki kelas yang tepat. 
b. Evaluasi Abstraksi dan Spesialisasi: Mampu mengevaluasi kapan sebaiknya 
menggunakan abstraksi dan spesialisasi dalam desain kelas. 
Standar Kompetensi 
1. Identifikasi peluang untuk abstraksi dan spesialisasi. 
2. Pengelompokan data dari tipe data terkait melalui referensi abstrak. 
Dasar Teori 
Pada pemrograman berorientasi objek (OOP), abstraksi dan spesialisasi adalah konsep 
kunci yang mendukung modularitas dan pemeliharaan kode. 
Kelas Abstrak 
Kelas abstrak merupakan cetak biru yang mendefinisikan perilaku atau properti umum 
yang dimiliki oleh sekelompok objek, tetapi tidak dapat diinstansiasi secara langsung. 
Kelas ini digunakan sebagai dasar untuk membuat kelas-kelas turunan yang lebih spesifik. 
Metode abstrak yang terdapat dalam kelas ini harus diimplementasikan oleh kelas 
turunan. 
Kelas abstrak berfungsi sebagai cara untuk menggeneralisasi atribut dan metode yang 
dapat diterapkan secara luas pada beberapa objek. Dalam studi kasus "Kendaraan," kelas 
abstrak Vehicle mencerminkan kendaraan secara umum, di mana semua kendaraan 
memiliki atribut seperti merk, model, dan kecepatan maksimal, serta metode abstrak 
seperti move() yang mendefinisikan tindakan bergerak, tetapi cara bergerak berbeda-
beda tergantung pada tipe kendaraan. 
Spesialisasi 
Spesialisasi terjadi ketika kita membuat kelas turunan dari kelas yang lebih umum (kelas 
induk) dan memperluas atau menyesuaikan fungsionalitas tersebut untuk memenuhi 
kebutuhan spesifik. Ini memungkinkan kita untuk menurunkan atribut dan metode dari 
kelas abstrak dan menambahkan detail atau perilaku khusus.

<!-- page 3 -->
53 
 
Dalam studi kasus "Kendaraan," kelas Car dan Bicycle adalah bentuk spesialisasi dari 
kelas abstrak Vehicle. Meskipun kedua kelas ini memiliki metode move(), cara 
implementasinya berbeda: mobil bergerak dengan mesin, sedangkan sepeda bergerak 
dengan kayuhan pedal. Hal ini menunjukkan spesialisasi dalam implementasi 
fungsionalitas. 
Generalisasi 
Generaliasi adalah proses mengidentifikasi kesamaan antara objek-objek tertentu untuk 
membentuk kelas dasar yang lebih umum. Ini adalah kebalikan dari spesialisasi, di mana 
kelas dasar dapat digunakan untuk merangkum properti umum dari objek-objek spesifik. 
Pada studi kasus "Pegawai," kita membuat generalisasi dengan mendefinisikan kelas 
abstrak Employee. Setiap pegawai memiliki atribut seperti nama, jabatan, dan gaji, tetapi 
perbedaan dalam cara mereka bekerja (penuh waktu atau paruh waktu) memerlukan 
spesialisasi. 
Kelas 
turunan 
FullTimeEmployee 
dan 
PartTimeEmployee 
mengimplementasikan metode khusus untuk menghitung gaji, yang mengacu pada 
spesialisasi dari kelas dasar. 
Penggunaan Abstraksi vs Spesialisasi dalam OOP 
Salah satu tujuan utama dalam OOP adalah mempermudah pemeliharaan kode dan 
mendorong penggunaan kembali komponen kode (reusability). Abstraksi digunakan 
untuk menyederhanakan representasi kompleks dan fokus pada apa yang penting untuk 
aplikasi tertentu, sedangkan spesialisasi memungkinkan kita menyesuaikan perilaku dan 
properti agar sesuai dengan konteks spesifik. Memahami kapan menggunakan abstraksi 
dan kapan menggunakan spesialisasi sangat penting untuk menghasilkan desain kelas 
yang efisien dan fleksibel. 
Dalam praktiknya, kemampuan untuk mengenali peluang abstraksi dan spesialisasi 
sangat penting untuk menghindari duplikasi kode dan memaksimalkan penggunaan ulang 
kode di berbagai konteks aplikasi. 
Praktikum Tertuntun - Studi Kasus 1: Kendaraan  
Tahap Persiapan 
Pada tahap ini, kita akan membuat desain dan implementasi sistem yang menggunakan 
konsep abstraksi dan spesialisasi dalam OOP. Kasus 1 ini akan mendemonstrasikan 
pembuatan kelas abstrak Vehicle dan kelas-kelas turunan Car serta Bicycle. Data dari 
kendaraan akan disimpan dalam file XML, yang akan berfungsi sebagai basis data 
sederhana. 
Persiapan yang dibutuhkan: 
1. Komputer dengan JDK (Java Development Kit) terinstal. 
2. IDE yang mendukung pengembangan Java (seperti IntelliJ IDEA atau Eclipse).

<!-- page 4 -->
54 
 
3. Library untuk bekerja dengan XML (Java DOM parser atau JAXB). 
Langkah-Langkah Algoritma 
1. Definisikan kelas abstrak Vehicle yang akan berisi atribut umum seperti merk, 
model, dan kecepatan maksimal, serta metode abstrak move(). 
2. Implementasikan kelas turunan Car dan Bicycle yang meng-override metode 
move() sesuai dengan karakteristik kendaraan. 
3. Buat metode untuk menyimpan dan membaca data kendaraan dari file XML. 
4. Bangun logika program untuk menambah, menampilkan, dan menyimpan kendaraan 
ke dalam file XML. 
5. Implementasikan program utama yang mengintegrasikan semua elemen untuk 
memanipulasi data kendaraan. 
Decomposisi Kasus 1 melalui Pendekatan Analisis dan Desain Berbasis Objek 
Analisis Berbasis Objek (OOP): 
1. Kelas abstrak Vehicle: merepresentasikan entitas umum dari kendaraan dengan 
atribut seperti merk, model, dan kecepatan maksimal. Ini akan mengandung metode 
abstrak move() yang akan diimplementasikan oleh kelas turunan. 
2. Kelas Car: spesialisasi dari Vehicle, yang mengimplementasikan cara bergerak 
dengan mesin (misalnya menampilkan "Car is moving with engine"). 
3. Kelas Bicycle: spesialisasi dari Vehicle, yang mengimplementasikan cara 
bergerak dengan pedal (misalnya menampilkan "Bicycle is moving with pedals"). 
4. Interaksi dengan XML: data kendaraan akan disimpan dalam file XML dengan format 
tertentu yang memungkinkan kita untuk menyimpan dan membaca kendaraan dari 
database sederhana berbasis file. 
Struktur Directory dan File 
Struktur directory yang diperlukan adalah sebagai berikut: 
/Kendaraan 
│ 
├── src 
│   ├── Vehicle.java 
│   ├── Car.java 
│   ├── Bicycle.java 
│   ├── Main.java 
│   └── XMLHandler.java 
│ 
└── data 
    └── vehicles.xml 
  
1. Vehicle.java: Kelas abstrak yang mendefinisikan atribut dan metode umum. 
2. Car.java dan Bicycle.java: Kelas turunan yang mengimplementasikan metode 
move().

<!-- page 5 -->
55 
 
3. Main.java: Program utama untuk memanipulasi data kendaraan. 
4. XMLHandler.java: Kelas untuk menangani penyimpanan dan pengambilan data dari 
file XML. 
5. vehicles.xml: File XML yang menyimpan data kendaraan. 
Rancangan Struktur JSON 
File XML akan menyimpan informasi tentang berbagai jenis kendaraan. Berikut adalah 
contoh struktur XML yang digunakan: 
<vehicles> 
    <vehicle> 
        <type>Car</type> 
        <brand>Toyota</brand> 
        <model>Camry</model> 
        <maxSpeed>240</maxSpeed> 
    </vehicle> 
    <vehicle> 
        <type>Bicycle</type> 
        <brand>Giant</brand> 
        <model>Escape 3</model> 
        <maxSpeed>45</maxSpeed> 
    </vehicle> 
</vehicles> 
  
  
Struktur ini berisi elemen <vehicles> yang memuat elemen <vehicle> dengan jenis 
kendaraan (Car atau Bicycle), merk, model, dan kecepatan maksimal. 
Implementasi Tiap Unit dengan Bahasa Python 
1. Kelas Vehicle :  
public abstract class Vehicle { 
    protected String brand; 
    protected String model; 
    protected int maxSpeed; 
  
    public Vehicle(String brand, String model, int maxSpeed) { 
        this.brand = brand; 
        this.model = model; 
        this.maxSpeed = maxSpeed; 
    } 
  
    public abstract void move(); 
  
    public String getBrand() { return brand; } 
    public String getModel() { return model; } 
    public int getMaxSpeed() { return maxSpeed; } 
} 
  
2. Kelas Car :  
public class Car extends Vehicle { 
    public Car(String brand, String model, int maxSpeed) { 
        super(brand, model, maxSpeed); 
    }

<!-- page 6 -->
56 
 
  
    @Override 
    public void move() { 
        System.out.println("Car is moving with engine."); 
    } 
} 
  
3. Kelas Bicycle :  
public class Bicycle extends Vehicle { 
    public Bicycle(String brand, String model, int maxSpeed) { 
        super(brand, model, maxSpeed); 
    } 
  
    @Override 
    public void move() { 
        System.out.println("Bicycle is moving with pedals."); 
    } 
} 
  
4. Kelas XMLHandler untuk Menangani XML: 
import javax.xml.parsers.*; 
import org.w3c.dom.*; 
import java.io.File; 
  
public class XMLHandler { 
  
    public static void saveToXML(Vehicle vehicle) { 
        // Implement logic to save vehicle object to XML file 
    } 
  
    public static Vehicle readFromXML(String filePath) { 
        // Implement logic to read vehicle data from XML file and return a Vehicle object 
        return null; 
    } 
} 
  
  
Integrasi Program 
Pada langkah ini, semua elemen (Vehicle, Car, Bicycle, XMLHandler) diintegrasikan ke 
dalam program utama di Main.java: 
public class Main { 
    public static void main(String[] args) { 
        Vehicle car = new Car("Toyota", "Camry", 240); 
        Vehicle bicycle = new Bicycle("Giant", "Escape 3", 45); 
  
        car.move(); 
        bicycle.move(); 
  
        XMLHandler.saveToXML(car); 
        XMLHandler.saveToXML(bicycle); 
    } 
}

<!-- page 7 -->
57 
 
Code Program Lengkap 
Kode program lengkap terdiri dari semua unit yang telah diimplementasikan 
(Vehicle.java, Car.java, Bicycle.java, XMLHandler.java, Main.java), yang semuanya 
terhubung dalam struktur folder proyek. 
Praktikum Mandiri – Studi Kasus 2: Pegawai 
Langkah-Langkah Algoritma 
1. Definisikan kelas abstrak Employee yang akan berisi atribut umum seperti nama, 
jabatan, dan gaji. Sertakan metode abstrak calculateSalary(), yang akan 
diimplementasikan oleh kelas turunan. 
2. Implementasikan kelas turunan FullTimeEmployee dan PartTimeEmployee 
yang meng-override metode calculateSalary(). Kelas FullTimeEmployee 
menghitung gaji tetap, sedangkan PartTimeEmployee menghitung gaji 
berdasarkan jam kerja. 
3. Buat metode untuk menyimpan dan membaca data pegawai dari file JSON. 
4. Bangun logika program untuk menambah, menampilkan, dan menyimpan data 
pegawai ke dalam file JSON. 
5. Implementasikan program utama yang mengintegrasikan semua elemen untuk 
memanipulasi data pegawai. 
Decomposisi Kasus 2 melalui Pendekatan Analisis dan Desain Berbasis Objek (OOP) 
Analisis Berbasis Objek (OOP): 
1. Kelas abstrak Employee: merepresentasikan entitas umum dari pegawai, dengan 
atribut seperti nama, jabatan, dan gaji. Metode abstrak calculateSalary() 
mendefinisikan cara menghitung gaji, tetapi implementasinya berbeda untuk 
pegawai penuh waktu dan paruh waktu. 
2. Kelas FullTimeEmployee: spesialisasi dari Employee, dengan implementasi 
metode calculateSalary() yang menghitung gaji tetap bulanan. 
3. Kelas PartTimeEmployee: spesialisasi dari Employee, dengan implementasi 
metode calculateSalary() yang menghitung gaji berdasarkan jam kerja dan tarif per 
jam. 
4. Interaksi dengan JSON: Data pegawai akan disimpan dalam file JSON, yang dapat 
digunakan untuk menyimpan dan membaca informasi pegawai dari database 
berbasis file. 
Rancangan Struktur XML 
Data pegawai akan disimpan dalam file JSON dengan struktur sebagai berikut:

<!-- page 8 -->
58 
 
{ 
    "employees": [ 
        { 
            "type": "FullTimeEmployee", 
            "name": "John Doe", 
            "position": "Manager", 
            "salary": 5000 
        }, 
        { 
            "type": "PartTimeEmployee", 
            "name": "Jane Smith", 
            "position": "Assistant", 
            "hourlyRate": 20, 
            "hoursWorked": 100, 
            "salary": 2000 
        } 
    ] 
} 
  
Struktur JSON ini berisi elemen employees yang menyimpan informasi tentang berbagai 
jenis pegawai, termasuk atribut yang relevan seperti nama, jabatan, dan gaji. Pegawai 
penuh waktu (FullTimeEmployee) memiliki gaji tetap, sementara pegawai paruh 
waktu (PartTimeEmployee) menyertakan atribut tambahan seperti tarif per jam 
(hourlyRate) dan jam kerja (hoursWorked). 
Tugas Laporan Praktikum 
1. Pertanyaan 1 (Elaborasi Pemahaman) 
Jelaskan perbedaan antara kelas abstrak, generalisasi, dan spesialisasi dalam konsep 
OOP! Dalam penjelasan Anda, sebutkan kapan sebaiknya kita menggunakan kelas 
abstrak dibandingkan dengan kelas konkret, serta bagaimana spesialisasi membantu 
dalam pengembangan program yang lebih modular dan fleksibel. Sertakan contoh 
dari studi kasus Kendaraan atau Pegawai yang telah Anda kerjakan. 
2. Pertanyaan 2(Studi Kasus Pemecahan Masalah) 
Buatlah program sederhana yang menerapkan konsep abstraksi dan spesialisasi 
untuk sistem manajemen Produk Elektronik. Anda harus membuat kelas abstrak 
Product dengan atribut seperti name, brand, dan price. Buat dua kelas turunan 
Laptop 
dan 
Smartphone 
yang 
mengimplementasikan 
metode 
abstrak 
getDetails(). Kelas Laptop harus memiliki atribut tambahan processorType, 
dan kelas Smartphone harus memiliki atribut tambahan screenSize. 
Buatlah program utama yang dapat menambahkan produk elektronik ke dalam list, 
menampilkan detail produk, serta menyimpan data produk ke dalam file JSON. 
 
Catatan: Tugas ini bertujuan untuk menguji kemampuan Anda dalam mengidentifikasi 
dan mengimplementasikan abstraksi dan spesialisasi dalam desain kelas, serta mengelola 
penyimpanan data dalam format file JSON.
