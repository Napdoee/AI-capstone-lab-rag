---
source: moodle-prac.labsi.web.id/course-20/modul-7-manajemen-dependensi-inheritance-dan-composition-file-Modul_207_20-_20praktikan.pdf
type: modul
course_id: 20
title: modul-7-manajemen-dependensi-inheritance-dan-composition-file-Modul_207_20-_20praktikan
pages: 11
---

# modul-7-manajemen-dependensi-inheritance-dan-composition-file-Modul_207_20-_20praktikan

<!-- page 1 -->
1

<!-- page 2 -->
1 
 
 
Modul Praktikum 7 : Manajemen 
Dependensi : Inheritance dan Composition 
Deskripsi Pertemuan 
Kasus 1: Kendaraan dan Mesin 
Deskripsi: Buat kelas Engine yang merepresentasikan mesin dengan atribut seperti tipe 
mesin dan kapasitas. Gunakan komposisi untuk menghubungkan kelas Car yang memiliki 
sebuah objek Engine, serta tambahkan metode untuk menampilkan informasi lengkap 
kendaraan beserta mesinnya. 
Kasus 2: Perusahaan dan Karyawan 
Deskripsi: Desain kelas Company yang memiliki daftar karyawan. Gunakan komposisi 
dengan kelas Employee, di mana setiap perusahaan menyimpan objek karyawan-
karyawan. Tambahkan metode untuk menambahkan karyawan dan menampilkan daftar 
karyawan yang bekerja di perusahaan tersebut. 
Syarat Kompetensi 
1. Pemahaman Mendalam tentang Konsep OOP: 
a. Pewarisan (Inheritance): Memahami konsep dasar pewarisan, yaitu bagaimana 
sebuah kelas dapat mewarisi atribut dan metode dari kelas induknya. 
b. Komposisi (Composition): Memahami konsep komposisi, yaitu bagaimana sebuah 
objek dapat terdiri dari objek-objek lain. 
c. Polimorfisme: Memahami konsep polimorfisme, yaitu kemampuan objek untuk 
mengambil banyak bentuk. 
2. Analisis Desain:

<!-- page 3 -->
2 
 
a. Identifikasi Hubungan Antar Objek: Mampu mengidentifikasi hubungan antara 
objek-objek dalam suatu sistem, apakah hubungan tersebut bersifat "is-a" 
(pewarisan) atau "has-a" (komposisi). 
b. Evaluasi Pilihan Desain: Mampu mengevaluasi kelebihan dan kekurangan dari 
menggunakan pewarisan atau komposisi dalam suatu situasi tertentu. 
c. Pertimbangan Kinerja dan Fleksibilitas: Mampu mempertimbangkan faktor-faktor 
seperti kinerja dan fleksibilitas saat memilih antara pewarisan dan komposisi. 
3. Manajemen Dependensi: 
a. Mengurangi Coupling: Memahami pentingnya mengurangi ketergantungan antar 
objek untuk meningkatkan fleksibilitas dan modularitas. 
b. Menggunakan Interface: Memahami konsep interface dan bagaimana 
menggunakannya untuk mengurangi coupling. 
Standar Kompetensi 
1. Rancang untuk manajemen dependensi menggunakan pewarisan (inheritance) dan 
komposisi (composition) 
2. Dependensi dan konstruktor 
Dasar Teori 
Dalam pemrograman berorientasi objek, salah satu tantangan utama adalah bagaimana 
mengelola hubungan dan dependensi antar objek agar sistem tetap modular, fleksibel, 
dan mudah dikembangkan. Ada dua pendekatan utama yang digunakan untuk menangani 
masalah ini, yaitu inheritance (pewarisan) dan composition (komposisi). Keduanya 
menawarkan cara yang berbeda dalam menyusun dan merancang hubungan antar objek. 
Inheritance (Pewarisan) 
Inheritance adalah konsep di mana sebuah kelas baru (kelas anak) mewarisi sifat dan 
perilaku dari kelas yang sudah ada (kelas induk). Hal ini memungkinkan penggunaan 
kembali kode dan mempromosikan hirarki dalam desain sistem. Melalui pewarisan, kelas 
anak dapat memperluas atau menyesuaikan perilaku kelas induk. 
Contoh umum inheritance adalah hubungan "is-a". Jika kita memiliki kelas Vehicle sebagai 
kelas induk, kelas seperti Car dan Motorcycle dapat mewarisi Vehicle karena keduanya 
merupakan jenis kendaraan. 
Keuntungan Pewarisan: 
a. Kode Reusabilitas: Kode yang sama tidak perlu ditulis ulang dalam kelas anak 
karena sudah diwarisi dari kelas induk. 
b. Hirarki yang Jelas: Memudahkan untuk memodelkan hubungan antar objek yang 
memiliki hirarki alami, seperti "kendaraan" yang dapat diturunkan menjadi 
"mobil" dan "motor". 
Kelemahan Pewarisan:

<!-- page 4 -->
3 
 
a. Terlalu Mengikat: Pewarisan menciptakan ketergantungan yang erat antara kelas 
anak dan kelas induk, sehingga perubahan pada kelas induk bisa mempengaruhi 
kelas anak. 
b. Fleksibilitas Terbatas: Pewarisan hanya cocok jika hubungan antara kelas bersifat 
alami. Ketika hubungan menjadi lebih kompleks, pewarisan bisa menjadi kurang 
fleksibel. 
Composition (Komposisi) 
Komposisi adalah konsep di mana sebuah objek berisi atau memiliki referensi ke objek 
lain sebagai komponennya, daripada mewarisinya. Dalam komposisi, hubungan antar 
objek bersifat "has-a" atau "memiliki". Misalnya, sebuah Car memiliki Engine, tetapi Car 
bukanlah Engine. Ini menunjukkan bahwa Car tidak perlu mewarisi Engine, melainkan 
menggunakannya sebagai bagian dari dirinya. 
Keuntungan Komposisi: 
a. Fleksibilitas Tinggi: Karena hubungan antar objek tidak mengikat, kita bisa 
mengganti atau memodifikasi komponen tanpa mengubah kelas utama. 
b. Low Coupling: Komposisi memungkinkan desain yang longgar antar objek, 
sehingga lebih mudah dalam memanage perubahan dan meningkatkan 
modularitas. 
c. Lebih Sesuai untuk Hubungan yang Kompleks: Komposisi dapat menangani 
hubungan yang lebih kompleks dan tidak kaku seperti pewarisan, di mana objek 
dapat memiliki beberapa komponen dengan fungsi yang berbeda. 
Kelemahan Komposisi: 
Lebih Rumit: Karena objek yang terkomposisi biasanya harus dibuat dan dikelola secara 
eksplisit, komposisi bisa lebih rumit dibandingkan pewarisan. 
Perbandingan Inheritance dan Composition 
Pemilihan antara inheritance dan composition sering kali bergantung pada kebutuhan 
desain perangkat lunak. Jika hubungan antar objek bersifat hirarkis dan sederhana, 
inheritance adalah pilihan yang tepat. Namun, jika sistem membutuhkan fleksibilitas dan 
modularitas yang lebih tinggi, composition lebih cocok digunakan. 
Dalam konteks studi kasus: 
1. Kasus 1: Kendaraan dan Mesin menggunakan composition di mana sebuah objek Car 
memiliki Engine sebagai bagian dari dirinya, karena Car bukanlah Engine, tetapi 
memiliki sebuah Engine. 
2. Kasus 2: Perusahaan dan Karyawan juga menggunakan composition, karena sebuah 
Company bukanlah Employee, tetapi memiliki daftar karyawan yang bekerja 
untuknya. Di sini, hubungan "has-a" sangat kuat dan lebih sesuai menggunakan 
komposisi. 
Manajemen Dependensi Antar Objek

<!-- page 5 -->
4 
 
Manajemen dependensi adalah praktik pengelolaan hubungan antar objek dalam sistem 
perangkat lunak. Tujuan utamanya adalah untuk mengurangi tight coupling 
(ketergantungan yang terlalu erat) dan meningkatkan modularitas serta keterhubungan 
yang fleksibel antar objek. 
Dalam pewarisan, dependensi antara kelas induk dan anak sangat erat. Ketika terjadi 
perubahan pada kelas induk, kelas anak mungkin juga memerlukan penyesuaian. 
Sebaliknya, dalam komposisi, kelas yang berkomposisi tetap dapat berdiri sendiri dan 
lebih mandiri, yang memungkinkan pemeliharaan dan pengembangan lebih mudah. 
Prinsip Desain Berbasis Composition over Inheritance 
Prinsip "Composition over Inheritance" adalah anjuran yang umum dalam desain 
perangkat lunak modern, yang menyarankan menggunakan komposisi sebagai 
pendekatan pertama sebelum memilih pewarisan. Prinsip ini bertujuan untuk menjaga 
sistem tetap fleksibel dan mudah diperluas, tanpa mengunci kelas ke dalam hierarki yang 
terlalu dalam. 
Pada studi kasus ini, kedua pendekatan dipraktikkan dengan menggunakan komposisi 
sebagai cara utama untuk menghubungkan objek-objek dalam sistem, baik antara Car dan 
Engine maupun antara Company dan Employee. 
Praktikum Tertuntun - Studi Kasus 1: Kendaraan dan Mesin (Car dan 
Engine) 
Pada bagian ini, kita akan membahas secara mendalam tentang implementasi studi 
kasus Kendaraan dan Mesin dengan pendekatan komposisi menggunakan bahasa 
pemrograman Java. Data program akan disimpan dalam format JSON untuk 
mempermudah penyimpanan informasi kendaraan dan mesin. Setiap langkah akan 
disusun secara sistematis agar mahasiswa dapat memahami relevansi studi kasus 
dengan topik, fokus, dan tujuan praktikum. 
Tahap Persiapan 
Pada tahap ini, mahasiswa akan mempersiapkan lingkungan pengembangan: 
1. IDE: Mahasiswa dapat menggunakan IDE seperti IntelliJ IDEA atau Eclipse. 
2. Library JSON: Pastikan Java memiliki pustaka untuk memproses JSON seperti 
org.json atau Gson. Pustaka ini diperlukan untuk membaca dan menulis data ke 
dalam file JSON. 
3. Struktur Direktori: Siapkan folder kerja dengan struktur yang mendukung 
pengembangan berbasis OOP dan file JSON sebagai database. 
Langkah-Langkah Algoritma 
Berikut adalah langkah-langkah algoritma untuk kasus Kendaraan dan Mesin:

<!-- page 6 -->
5 
 
1. Buat kelas Engine: 
a. Atribut: tipe mesin, kapasitas mesin. 
b. Metode: menampilkan informasi mesin. 
2. Buat kelas Car: 
a. Atribut: merek mobil, model, tahun pembuatan, objek Engine. 
b. Metode: menampilkan informasi mobil lengkap beserta mesin. 
3. Tambahkan fungsi untuk menyimpan informasi kendaraan dalam file JSON: 
a. Serialize objek Car beserta atributnya ke dalam format JSON. 
b. Simpan data ini dalam file JSON untuk persistent storage. 
4. Tambahkan fungsi untuk membaca informasi kendaraan dari file JSON: 
Deserialize data dari file JSON dan buat objek Car kembali berdasarkan informasi 
tersebut. 
Decomposisi Kasus 1 : Analisis dan Desain Berbasis Objek (OOP) 
Pendekatan OOP dalam kasus ini menggunakan komposisi, di mana sebuah objek Car 
memiliki komponen Engine. Dengan demikian, Car bukanlah subclass dari Engine, tetapi 
memiliki hubungan komposisi "has-a" dengan Engine. 
Analisis Objek: 
1. Engine: Representasi dari mesin dengan atribut-atribut penting seperti tipe dan 
kapasitas. 
2. Car: Representasi dari kendaraan yang memiliki Engine sebagai bagian dari 
atributnya, beserta atribut lain seperti merek dan model. 
Desain Kelas: 
1. Class Engine: 
a. Atribut: type, capacity. 
b. Metode: getType(), getCapacity(), displayEngineInfo(). 
2. Class Car: 
a. Atribut: brand, model, year, engine (objek dari kelas Engine). 
b. Metode: getBrand(), getModel(), getYear(), displayCarInfo(). 
Struktur Directory dan File 
Struktur direktori untuk program ini: 
/KendaraanMesin 
    /src 
        /main 
            /java 
                /com/kendaraan 
                    Car.java 
                    Engine.java

<!-- page 7 -->
6 
 
                    Main.java 
            /resources 
                cars.json 
  
1. src/main/java: Direktori untuk kode sumber program. 
2. src/resources: Direktori untuk menyimpan file JSON yang menyimpan data 
kendaraan. 
Rancangan Struktur JSON 
Data kendaraan dan mesin akan disimpan dalam file JSON. Berikut adalah contoh struktur 
JSON yang digunakan: 
{ 
  "cars": [ 
    { 
      "brand": "Toyota", 
      "model": "Corolla", 
      "year": 2020, 
      "engine": { 
        "type": "V6", 
        "capacity": 2.5 
      } 
    }, 
    { 
      "brand": "Honda", 
      "model": "Civic", 
      "year": 2019, 
      "engine": { 
        "type": "V4", 
        "capacity": 1.8 
      } 
    } 
  ] 
} 
  
  
  
Setiap objek Car memiliki atribut brand, model, year, dan sebuah objek engine yang 
menyimpan informasi mesin. 
Implementasi Tiap Unit dengan Bahasa Java 
1. Class Engine 
public class Engine { 
    private String type; 
    private double capacity; 
  
    public Engine(String type, double capacity) { 
        this.type = type; 
        this.capacity = capacity; 
    } 
  
    public String getType() { 
        return type; 
    }

<!-- page 8 -->
7 
 
  
    public double getCapacity() { 
        return capacity; 
    } 
  
    public void displayEngineInfo() { 
        System.out.println("Engine Type: " + type); 
        System.out.println("Engine Capacity: " + capacity + "L"); 
    } 
} 
  
2.  Class Car 
public class Car { 
    private String brand; 
    private String model; 
    private int year; 
    private Engine engine; 
  
    public Car(String brand, String model, int year, Engine engine) { 
        this.brand = brand; 
        this.model = model; 
        this.year = year; 
        this.engine = engine; 
    } 
  
    public void displayCarInfo() { 
        System.out.println("Car Brand: " + brand); 
        System.out.println("Car Model: " + model); 
        System.out.println("Manufacture Year: " + year); 
        engine.displayEngineInfo(); 
    } 
} 
  
  
Integrasi Program 
Setelah kelas Engine dan Car diimplementasikan, berikut adalah langkah-langkah untuk 
menyatukan program, termasuk membaca dan menulis ke file JSON menggunakan 
pustaka seperti Gson. 
Main Class (Menggunakan Gson untuk JSON) 
import com.google.gson.Gson; 
import com.google.gson.GsonBuilder; 
  
import java.io.FileWriter; 
import java.io.FileReader; 
import java.io.IOException; 
  
public class Main { 
    public static void main(String[] args) { 
        // Membuat objek engine dan car 
        Engine engine1 = new Engine("V6", 2.5); 
        Car car1 = new Car("Toyota", "Corolla", 2020, engine1); 
  
        // Menyimpan data ke file JSON 
        Gson gson = new GsonBuilder().setPrettyPrinting().create(); 
        try (FileWriter writer = new FileWriter("src/resources/cars.json")) { 
            gson.toJson(car1, writer); 
        } catch (IOException e) {

<!-- page 9 -->
8 
 
            e.printStackTrace(); 
        } 
  
        // Membaca data dari file JSON 
        try (FileReader reader = new FileReader("src/resources/cars.json")) { 
            Car carFromJson = gson.fromJson(reader, Car.class); 
            carFromJson.displayCarInfo(); 
        } catch (IOException e) { 
            e.printStackTrace(); 
        } 
    } 
} 
  
Code Program Lengkap 
Program lengkap akan mencakup semua kelas yang telah dijelaskan di atas. Mahasiswa 
diminta untuk menjalankan program ini dan mengamati bagaimana objek Car dan Engine 
dihubungkan menggunakan komposisi, dan bagaimana data disimpan serta dibaca dari 
file JSON. 
Praktikum Mandiri – Studi Kasus 2: Perusahaan dan Karyawan (Company 
dan Employee) 
Pada bagian ini, mahasiswa akan menerapkan prinsip komposisi untuk merancang sistem 
yang terdiri dari kelas Company dan Employee. Setiap Company memiliki daftar 
karyawan, dan data program akan disimpan dalam file XML. Fokusnya adalah bagaimana 
menggunakan komposisi untuk menghubungkan objek-objek tersebut dalam konteks 
perusahaan dan karyawannya. 
Langkah-Langkah Algoritma 
Berikut adalah langkah-langkah algoritma untuk kasus Perusahaan dan Karyawan: 
1. Buat kelas Employee: 
a. Atribut: nama, ID karyawan, posisi, gaji. 
b. Metode: menampilkan informasi karyawan. 
2. Buat kelas Company: 
a. Atribut: nama perusahaan, alamat, daftar karyawan (list objek Employee). 
b. Metode: menambah karyawan baru ke daftar, menampilkan daftar karyawan 
beserta detailnya. 
3. Tambahkan fungsi untuk menyimpan informasi perusahaan dan karyawan ke 
dalam file XML: 
a. Serialize objek Company dan seluruh karyawannya ke dalam format XML. 
b. Simpan informasi ini ke dalam file XML. 
4. Tambahkan fungsi untuk membaca informasi dari file XML: 
Deserialize data dari file XML dan buat objek Company kembali berdasarkan 
informasi tersebut, termasuk daftar karyawan.

<!-- page 10 -->
9 
 
Decomposisi Kasus 2 : Analisis dan Desain Berbasis Objek (OOP) 
Pada kasus ini, hubungan antara Company dan Employee merupakan hubungan 
komposisi, di mana sebuah perusahaan memiliki (dan mengelola) daftar karyawan. Setiap 
karyawan merupakan objek mandiri, namun objek tersebut terkait erat dengan objek 
perusahaan melalui hubungan "has-a". 
Analisis Objek: 
1. Employee: Mewakili karyawan perusahaan dengan atribut seperti nama, ID, posisi, 
dan gaji. 
2. Company: Mewakili perusahaan yang memiliki beberapa karyawan. Perusahaan 
memiliki daftar objek Employee yang dikelola menggunakan komposisi. 
Desain Kelas: 
1. Class Employee: 
a. Atribut: name, employeeID, position, salary. 
b. Metode: 
getName(), 
getEmployeeID(), 
getPosition(), 
getSalary(), displayEmployeeInfo(). 
2. Class Company: 
a. Atribut: companyName, address, employees (list objek dari Employee). 
b. Metode: 
addEmployee(), 
displayCompanyInfo(), 
displayEmployeeList(). 
Rancangan Struktur XML 
Data perusahaan dan daftar karyawannya akan disimpan dalam file XML dengan struktur 
hierarkis yang merepresentasikan objek Company dan Employee. Berikut adalah contoh 
rancangan struktur XML: 
<company> 
    <companyName>PT Sukses Makmur</companyName> 
    <address>Jl. Merdeka No. 45, Jakarta</address> 
    <employees> 
        <employee> 
            <name>John Doe</name> 
            <employeeID>001</employeeID> 
            <position>Manager</position> 
            <salary>10000000</salary> 
        </employee> 
        <employee> 
            <name>Jane Smith</name> 
            <employeeID>002</employeeID> 
            <position>Developer</position> 
            <salary>8000000</salary> 
        </employee> 
    </employees> 
</company>

<!-- page 11 -->
10 
 
  
Penjelasan Struktur: 
<company>: Tag utama yang merepresentasikan sebuah perusahaan. 
1. <companyName>: Nama perusahaan. 
2. <address>: Alamat perusahaan. 
3. <employees>: Daftar karyawan, di mana setiap karyawan didefinisikan dengan tag 
<employee>. 
4. <name>: Nama karyawan. 
5. <employeeID>: ID unik setiap karyawan. 
6. <position>: Posisi/jabatan karyawan di perusahaan. 
7. <salary>: Gaji karyawan. 
Mahasiswa diharapkan menggunakan struktur ini untuk mengimplementasikan proses 
penyimpanan dan pembacaan data perusahaan serta karyawan ke dan dari file XML. 
Dengan menggunakan struktur XML ini, mahasiswa akan belajar bagaimana data 
perusahaan dan karyawan diorganisasi secara hierarkis dan disimpan dalam format yang 
memungkinkan untuk pemrosesan lebih lanjut, baik untuk membaca maupun menulis ke 
dalam file.
