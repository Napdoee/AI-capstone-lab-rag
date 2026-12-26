---
source: moodle-prac.labsi.web.id/course-20/modul-8-file-Modul_20-_208_20-_20Praktikum_20Struktur_20Data_202025.pdf
type: modul
course_id: 20
title: modul-8-file-Modul_20-_208_20-_20Praktikum_20Struktur_20Data_202025
pages: 14
---

# modul-8-file-Modul_20-_208_20-_20Praktikum_20Struktur_20Data_202025

<!-- page 1 -->
1

<!-- page 2 -->
1 
 
 
Modul Praktikum 8 : Enkapsulation, 
Otonomi Objek, Pewarisan Tunggal dan 
Ganda 
Deskripsi Pertemuan 
Kasus 1: Akun Bank 
Deskripsi: Desain kelas BankAccount dengan atribut saldo yang dienkapsulasi (private) 
dan metode deposit() serta withdraw(). Gunakan visibilitas yang tepat untuk melindungi 
data akun dan hanya mengizinkan modifikasi melalui metode yang disediakan. 
Kasus 2: Alat Musik Elektronik 
Deskripsi: Buat kelas Instrument dan ElectronicDevice menggunakan pewarisan ganda 
(mixin). Kelas turunan ElectricGuitar akan menggabungkan properti dari kedua kelas, 
serta menerapkan antarmuka Playable untuk mendefinisikan metode play() yang wajib 
diimplementasikan oleh setiap instrumen musik. 
Syarat Kompetensi 
1. Pemahaman Mendalam tentang Konsep OOP: 
a. Enkapsulasi: Memahami konsep menyembunyikan detail implementasi dan hanya 
mengekspos fitur yang diperlukan. 
b. Pewarisan: Memahami konsep pewarisan, yaitu bagaimana sebuah kelas dapat 
mewarisi atribut dan metode dari kelas induknya. 
c. Polimorfisme: Memahami konsep polimorfisme, yaitu kemampuan objek untuk 
mengambil banyak bentuk. 
d. Abstraksi: Memahami konsep abstraksi, yaitu menyederhanakan kompleksitas 
dengan mengidentifikasi karakteristik penting dari suatu objek.

<!-- page 3 -->
2 
 
2. Visibilitas Anggota Kelas: 
a. Public, Private, Protected: Memahami perbedaan antara ketiga jenis visibilitas dan 
kapan harus menggunakan masing-masing. 
b. Aksesibilitas: Memahami bagaimana visibilitas mempengaruhi akses terhadap 
anggota kelas dari kelas lain. 
3. Pewarisan Tunggal dan Ganda: 
a. Pewarisan Tunggal: Memahami konsep pewarisan tunggal, yaitu sebuah kelas 
hanya dapat mewarisi dari satu kelas induk. 
b. Pewarisan Ganda: Memahami konsep pewarisan ganda, yaitu sebuah kelas dapat 
mewarisi dari beberapa kelas induk (meskipun tidak semua bahasa mendukung). 
c. Antarmuka: Memahami konsep antarmuka sebagai kontrak yang mendefinisikan 
metode 
yang 
harus 
diimplementasikan 
oleh 
kelas 
yang 
mengimplementasikannya. 
d. Mixin: Memahami konsep mixin sebagai cara untuk menambahkan perilaku ke 
kelas tanpa menggunakan pewarisan ganda. 
4. Otonomi Objek: 
a. Integritas Data: Memahami pentingnya melindungi data objek dari akses yang 
tidak sah. 
b. Enkapsulasi untuk Otonomi: Memahami bagaimana enkapsulasi dapat digunakan 
untuk menjaga integritas data objek. 
Standar Kompetensi 
1. Fitur bahasa untuk mengelompokkan dan mengatur visibilitas dan aksesibilitas 
anggota dalam sebuah kelas. 
2. Rancang untuk otonomi dan integritas objek menggunakan teknik enkapsulasi. 
3. Refaktor untuk enkapsulasi. 
4. Pemisahan ketergantungan (decoupling) menggunakan enkapsulasi. 
5. Ekstensibilitas objek dan penggunaan ulang melalui pewarisan ("adalah jenis dari"). 
6. Pewarisan tunggal dan ganda. 
7. Ekstensibilitas objek dan penggunaan ulang melalui komposisi ("memiliki"). 
8. Antarmuka (interfaces) dan mixins sebagai alternatif untuk pewarisan ganda. 
9. Ekstensibilitas objek dan penggunaan ulang melalui delegasi ("mengenal"). 
Dasar Teori 
Konsep Enkapsulasi dalam Pemrograman Berorientasi Objek (PBO) 
Enkapsulasi merupakan salah satu pilar utama dalam PBO yang berperan dalam menjaga 
otonomi dan integritas objek. Konsep ini menekankan bahwa data dan metode dalam 
suatu objek harus disembunyikan (hidden) dari akses langsung oleh objek lain, serta 
hanya dapat diakses melalui metode atau antarmuka tertentu. Hal ini memastikan bahwa

<!-- page 4 -->
3 
 
aksesibilitas dan modifikasi terhadap atribut hanya bisa dilakukan melalui kontrol 
terpusat menggunakan visibilitas tertentu (misalnya, private, protected, dan public). 
Dalam studi kasus Akun Bank, saldo yang dienkapsulasi (private) hanya bisa diubah 
melalui metode seperti deposit() dan withdraw(). 
Visibilitas: 
1. Public: Anggota kelas dapat diakses dari luar kelas. 
2. Private: Anggota kelas hanya dapat diakses dari dalam kelas itu sendiri. 
3. Protected: Anggota kelas hanya dapat diakses oleh kelas itu sendiri dan turunannya. 
Enkapsulasi tidak hanya melindungi data internal objek tetapi juga meminimalkan 
ketergantungan antar objek, menjaga agar perubahan pada satu bagian sistem tidak 
langsung mempengaruhi bagian lainnya. 
Otonomi dan Integritas Objek 
Dalam konteks PBO, otonomi objek berarti bahwa setiap objek bertanggung jawab atas 
data dan perilakunya sendiri. Kelas-kelas dirancang agar memiliki integritas internal, yang 
dicapai dengan menjaga data penting agar tidak dapat diakses secara sembarangan dan 
hanya dimodifikasi oleh metode yang sah. Studi kasus BankAccount menekankan 
pentingnya teknik ini untuk memastikan bahwa saldo tidak bisa dimodifikasi langsung 
oleh pengguna, melainkan hanya melalui mekanisme yang telah ditentukan. 
Pewarisan dalam Pemrograman Berorientasi Objek 
Pewarisan (inheritance) memungkinkan sebuah kelas untuk mewarisi atribut dan 
metode dari kelas lain, yang memudahkan dalam pengembangan aplikasi karena kode 
yang sama dapat digunakan kembali. 
1. Pewarisan Tunggal: Kelas turunan mewarisi dari satu kelas induk saja. Ini membantu 
menciptakan hierarki yang jelas. 
2. Pewarisan Ganda: Kelas turunan dapat mewarisi dari dua atau lebih kelas induk, 
tetapi ini berpotensi menimbulkan konflik karena dua kelas bisa memiliki metode 
dengan nama yang sama. 
Pada bahasa pemrograman yang tidak mendukung pewarisan ganda secara langsung, 
seperti Java, antarmuka (interface) dan mixin dapat digunakan sebagai alternatif untuk 
menggabungkan berbagai perilaku. Contoh implementasi ini ada pada studi kasus Alat 
Musik Elektronik, di mana kelas ElectricGuitar menggabungkan sifat dari dua kelas 
induk (Instrument dan ElectronicDevice) menggunakan teknik pewarisan ganda 
dan mengimplementasikan antarmuka Playable. 
Antarmuka (Interface) dan Mixin sebagai Alternatif Pewarisan Ganda 
Dalam beberapa kasus, pewarisan tunggal lebih disukai karena menghindari 
kompleksitas. Namun, ketika ada kebutuhan untuk menggabungkan sifat-sifat dari 
beberapa kelas, interface dan mixin dapat digunakan.

<!-- page 5 -->
4 
 
1. Antarmuka (interface) mendefinisikan kontrak atau perilaku yang harus 
diimplementasikan oleh kelas yang menggunakannya. Pada studi kasus, antarmuka 
Playable digunakan untuk memastikan bahwa semua alat musik elektronik 
memiliki metode play(). 
2. Mixin memungkinkan sebuah kelas untuk menggabungkan perilaku dari beberapa 
sumber tanpa harus menggunakan pewarisan ganda secara eksplisit. Pada kasus 
ElectricGuitar, teknik ini diterapkan untuk menggabungkan properti dari 
Instrument dan ElectronicDevice. 
Manfaat dan Tantangan Enkapsulasi serta Pewarisan 
Penerapan enkapsulasi dan pewarisan dalam desain perangkat lunak menawarkan 
beberapa manfaat: 
1. Pemeliharaan kode lebih mudah: Perubahan pada kelas induk secara otomatis 
memengaruhi kelas turunannya. 
2. Penggunaan kembali kode: Kelas baru dapat dibangun dengan menggunakan ulang 
logika yang ada. 
3. Keamanan data: Enkapsulasi memastikan bahwa data hanya bisa dimodifikasi 
melalui jalur yang tepat. 
Namun, tantangan dalam penerapan konsep ini juga perlu diperhatikan: 
1. Konflik pada pewarisan ganda: Dua kelas induk bisa memiliki metode dengan nama 
yang sama, memunculkan ambiguitas. 
2. Kompleksitas antarmuka: Terlalu banyak antarmuka dapat mempersulit pengelolaan 
kode. 
Melalui studi kasus Akun Bank dan Alat Musik Elektronik, mahasiswa diharapkan dapat 
memahami dan mengaplikasikan konsep-konsep ini dalam situasi nyata, serta 
mengetahui kapan dan bagaimana menggunakan pewarisan tunggal, pewarisan ganda, 
mixin, dan antarmuka untuk mencapai desain yang efisien dan berkelanjutan. 
Kesimpulan 
Dasar teori ini menjelaskan bahwa enkapsulasi, otonomi objek, dan pewarisan 
merupakan komponen penting dalam desain aplikasi berorientasi objek. Dengan 
menerapkan teknik-teknik ini, mahasiswa akan belajar untuk merancang sistem 
perangkat lunak yang modular, aman, dan mudah dipelihara. Studi kasus dalam 
praktikum ini tidak hanya melatih pemahaman konseptual tetapi juga keterampilan teknis 
dalam menerapkan enkapsulasi dan pewarisan pada objek nyata. 
Praktikum Tertuntun - Studi Kasus 1: Akun Bank 
Tahap Persiapan 
Pada tahap ini, mahasiswa diminta mempersiapkan:

<!-- page 6 -->
5 
 
1. Lingkungan Pengembangan: 
a. Install JDK (Java Development Kit). 
b. Pastikan IDE seperti IntelliJ IDEA, Eclipse, atau NetBeans sudah terpasang. 
c. Tambahkan pustaka terkait pemrosesan XML (seperti javax.xml atau JDOM jika 
dibutuhkan). 
2. Pemahaman Konsep: 
a. Memahami konsep enkapsulasi dan visibilitas atribut (private, public). 
b. Memahami cara menyimpan dan mengambil data menggunakan file XML. 
c. Memahami penerapan metode akses (getter dan setter) dalam objek. 
3. Tujuan Akhir: 
Membuat program Java yang menyimpan data akun bank (saldo dan ID pengguna) 
dalam file XML dan memodifikasinya melalui metode deposit() dan 
withdraw(). 
Langkah-Langkah Algoritma 
Berikut adalah langkah-langkah utama algoritma untuk studi kasus ini: 
1. Inisialisasi kelas BankAccount dengan atribut id dan saldo. 
2. Gunakan metode enkapsulasi dengan mendeklarasikan atribut sebagai private dan 
menyediakan akses melalui metode publik (getId(), getSaldo()). 
3. Implementasikan metode deposit() dan withdraw() yang memodifikasi saldo. 
4. Simpan data akun ke dalam file XML setelah setiap transaksi. 
5. Muat data akun dari XML saat aplikasi dijalankan kembali. 
6. Tampilkan informasi akun ke pengguna dan izinkan input untuk deposit atau 
withdraw. 
Decomposisi Kasus 1 : Analisis dan Desain Berbasis Objek (OOP) 
Identifikasi Objek dan Atribut: 
1. BankAccount: Objek yang berisi data akun.  
Atribut: 
a. id (ID akun, String). 
b. saldo (Saldo akun, double). 
2. Metode: 
a. deposit(double amount): Menambah saldo. 
b. withdraw(double amount): Mengurangi saldo (jika saldo mencukupi). 
c. saveToXML(): Menyimpan data akun dalam file XML. 
d. loadFromXML(): Memuat data akun dari file XML.

<!-- page 7 -->
6 
 
Desain Diagram Kelas Sederhana: 
+--------------------+ 
|    BankAccount     | 
+--------------------+ 
| - id: String       | 
| - saldo: double    | 
+--------------------+ 
| + getId(): String  | 
| + getSaldo(): double | 
| + deposit(amount): void | 
| + withdraw(amount): void | 
| + saveToXML(): void  | 
| + loadFromXML(): void | 
+--------------------+ 
  
Struktur Directory dan File 
/BankAccountApp 
│ 
├── /src 
│   ├── BankAccount.java 
│   └── MainApp.java 
├── /data 
│   └── accounts.xml 
└── README.md 
 
Rancangan Struktur XML 
Data akun disimpan dalam file accounts.xml dengan struktur berikut: 
<?xml version="1.0" encoding="UTF-8"?> 
<accounts> 
  <account> 
    <id>12345</id> 
    <saldo>5000.0</saldo> 
  </account> 
</accounts> 
  
Implementasi Tiap Unit dengan Bahasa Java 
1. BankAccount.java 
import javax.xml.parsers.*; 
import javax.xml.transform.*; 
import javax.xml.transform.dom.*; 
import javax.xml.transform.stream.*; 
import org.w3c.dom.*; 
import java.io.*; 
  
public class BankAccount { 
    private String id; 
    private double saldo; 
  
    public BankAccount(String id, double saldo) { 
        this.id = id; 
        this.saldo = saldo; 
    }

<!-- page 8 -->
7 
 
  
    public String getId() { 
        return id; 
    } 
  
    public double getSaldo() { 
        return saldo; 
    } 
  
    public void deposit(double amount) { 
        if (amount > 0) { 
            saldo += amount; 
            saveToXML(); 
        } 
    } 
  
    public void withdraw(double amount) { 
        if (amount > 0 && amount <= saldo) { 
            saldo -= amount; 
            saveToXML(); 
        } 
    } 
  
    public void saveToXML() { 
        try { 
            DocumentBuilderFactory factory = DocumentBuilderFactory.newInstance(); 
            DocumentBuilder builder = factory.newDocumentBuilder(); 
            Document doc = builder.newDocument(); 
  
            Element root = doc.createElement("accounts"); 
            doc.appendChild(root); 
  
            Element account = doc.createElement("account"); 
            root.appendChild(account); 
  
            Element idElement = doc.createElement("id"); 
            idElement.appendChild(doc.createTextNode(id)); 
            account.appendChild(idElement); 
  
            Element saldoElement = doc.createElement("saldo"); 
            saldoElement.appendChild(doc.createTextNode(String.valueOf(saldo))); 
            account.appendChild(saldoElement); 
  
            TransformerFactory transformerFactory = TransformerFactory.newInstance(); 
            Transformer transformer = transformerFactory.newTransformer(); 
            DOMSource source = new DOMSource(doc); 
            StreamResult result = new StreamResult(new File("data/accounts.xml")); 
  
            transformer.transform(source, result); 
        } catch (Exception e) { 
            e.printStackTrace(); 
        } 
    } 
  
    public static BankAccount loadFromXML() { 
        try { 
            File xmlFile = new File("data/accounts.xml"); 
            if (!xmlFile.exists()) return null; 
  
            DocumentBuilderFactory factory = DocumentBuilderFactory.newInstance(); 
            DocumentBuilder builder = factory.newDocumentBuilder(); 
            Document doc = builder.parse(xmlFile); 
  
            doc.getDocumentElement().normalize(); 
            Node accountNode = doc.getElementsByTagName("account").item(0);

<!-- page 9 -->
8 
 
  
            if (accountNode.getNodeType() == Node.ELEMENT_NODE) { 
                Element accountElement = (Element) accountNode; 
                String id = 
accountElement.getElementsByTagName("id").item(0).getTextContent(); 
                double saldo = 
Double.parseDouble(accountElement.getElementsByTagName("saldo").item(0).getTextContent()); 
                return new BankAccount(id, saldo); 
            } 
        } catch (Exception e) { 
            e.printStackTrace(); 
        } 
        return null; 
    } 
} 
  
  
2. MainApp.java 
import java.util.Scanner; 
  
public class MainApp { 
    public static void main(String[] args) { 
        BankAccount account = BankAccount.loadFromXML(); 
        if (account == null) { 
            account = new BankAccount("12345", 0.0); 
            account.saveToXML(); 
        } 
  
        Scanner scanner = new Scanner(System.in); 
        while (true) { 
            System.out.println("ID Akun: " + account.getId()); 
            System.out.println("Saldo: " + account.getSaldo()); 
            System.out.println("1. Deposit"); 
            System.out.println("2. Withdraw"); 
            System.out.println("3. Keluar"); 
            System.out.print("Pilih: "); 
            int pilihan = scanner.nextInt(); 
  
            if (pilihan == 1) { 
                System.out.print("Masukkan jumlah deposit: "); 
                double amount = scanner.nextDouble(); 
                account.deposit(amount); 
            } else if (pilihan == 2) { 
                System.out.print("Masukkan jumlah withdraw: "); 
                double amount = scanner.nextDouble(); 
                account.withdraw(amount); 
            } else if (pilihan == 3) { 
                break; 
            } 
        } 
        scanner.close(); 
    } 
} 
  
  
  
Integrasi Program 
Program terintegrasi dengan dua file utama: BankAccount.java dan MainApp.java. 
Program ini akan:

<!-- page 10 -->
9 
 
1. Memuat data akun dari file XML. 
2. Memungkinkan pengguna melakukan deposit atau withdraw. 
3. Memperbarui saldo dan menyimpannya kembali ke XML. 
Code Program Lengkap 
Seluruh kode telah disediakan di atas. Pastikan direktori data telah dibuat untuk 
menyimpan file accounts.xml. 
Praktikum Mandiri – Studi Kasus 2: Alat Musik Elektronik 
Langkah-Langkah Algoritma 
1. Inisialisasi Kelas Instrument dan ElectronicDevice: 
a. Kelas Instrument memiliki atribut nama alat musik dan metode abstrak 
play(). 
b. Kelas ElectronicDevice menyimpan status daya (on/off) dan memiliki metode 
untuk menyalakan dan mematikan perangkat. 
2. Membuat Kelas ElectricGuitar sebagai Kelas Turunan: 
a. Kelas ElectricGuitar mewarisi dari Instrument dan ElectronicDevice 
(menggunakan pewarisan ganda dengan teknik mixin). 
b. Implementasikan antarmuka Playable untuk memastikan setiap alat musik 
memiliki metode play(). 
3. Menyimpan dan Mengambil Data dari File JSON: 
a. Data seperti nama instrumen, status daya, dan status penggunaan disimpan dalam 
file JSON. 
b. Implementasikan metode untuk membaca dan menyimpan data alat musik 
elektronik dalam format JSON. 
4. Interaksi Pengguna: 
a. Program meminta input untuk mengaktifkan/mematikan perangkat dan 
memainkan alat musik. 
b. Perubahan status alat musik tersimpan dalam file JSON setelah setiap interaksi. 
Decomposisi Kasus 2 : Analisis dan Desain Berbasis Objek (OOP) 
Identifikasi Objek dan Atribut: 
1. Instrument (kelas induk 1): 
a. Atribut: name (nama instrumen) 
b. Metode: 
play(): Metode abstrak untuk memainkan instrumen. 
2. ElectronicDevice (kelas induk 2): 
a. Atribut: powerStatus (boolean)

<!-- page 11 -->
10 
 
b. Metode: 
1) turnOn(): Menyalakan perangkat. 
2) turnOff(): Mematikan perangkat. 
3. Playable (Antarmuka): 
Metode: play(): Harus diimplementasikan oleh semua alat musik. 
4. ElectricGuitar (kelas turunan): 
a. Mewarisi dari Instrument dan ElectronicDevice. 
b. Mengimplementasikan Playable dengan mendefinisikan metode play() untuk gitar 
elektrik. 
Desain Diagram Kelas Sederhana: 
+--------------------+         +------------------------+ 
|    Instrument      |         |   ElectronicDevice     | 
+--------------------+         +------------------------+ 
| - name: String     |         | - powerStatus: boolean | 
+--------------------+         +------------------------+ 
| + play(): void     |         | + turnOn(): void       | 
| (abstrak)          |         | + turnOff(): void      | 
+--------------------+         +------------------------+ 
  
            +-------------------------------+ 
            |         ElectricGuitar        | 
            +-------------------------------+ 
            | + play(): void                | 
            | Mewarisi Instrument dan       | 
            | ElectronicDevice              | 
            +-------------------------------+ 
  
  
Rancangan Struktur JSON 
Data setiap alat musik elektronik akan disimpan dalam file instruments.json dengan 
struktur berikut: 
{ 
  "instruments": [ 
    { 
      "name": "Electric Guitar", 
      "powerStatus": true, 
      "playing": false 
    } 
  ] 
} 
  
Kode Program Java: Implementasi Tiap Unit 
1. Instrument.java 
public abstract class Instrument { 
    protected String name;

<!-- page 12 -->
11 
 
  
    public Instrument(String name) { 
        this.name = name; 
    } 
  
    public abstract void play(); 
} 
  
2. ElectronicDevice.java 
public class ElectronicDevice { 
    private boolean powerStatus; 
  
    public void turnOn() { 
        powerStatus = true; 
        System.out.println("Device is turned on."); 
    } 
  
    public void turnOff() { 
        powerStatus = false; 
        System.out.println("Device is turned off."); 
    } 
  
    public boolean isPoweredOn() { 
        return powerStatus; 
    } 
} 
  
3. Playable.java 
public interface Playable { 
    void play(); 
} 
  
4. ElectricGuitar.java 
import org.json.simple.JSONObject; 
import org.json.simple.parser.JSONParser; 
import java.io.FileReader; 
import java.io.FileWriter; 
  
public class ElectricGuitar extends Instrument implements Playable { 
    private ElectronicDevice device; 
    private boolean isPlaying; 
  
    public ElectricGuitar(String name) { 
        super(name); 
        this.device = new ElectronicDevice(); 
        this.isPlaying = false; 
    } 
  
    @Override 
    public void play() { 
        if (device.isPoweredOn()) { 
            isPlaying = true; 
            System.out.println(name + " is playing."); 
        } else { 
            System.out.println("Turn on the device first."); 
        } 
        saveToJSON(); 
    }

<!-- page 13 -->
12 
 
  
    public void turnOn() { 
        device.turnOn(); 
        saveToJSON(); 
    } 
  
    public void turnOff() { 
        device.turnOff(); 
        saveToJSON(); 
    } 
  
    public void saveToJSON() { 
        JSONObject instrumentDetails = new JSONObject(); 
        instrumentDetails.put("name", name); 
        instrumentDetails.put("powerStatus", device.isPoweredOn()); 
        instrumentDetails.put("playing", isPlaying); 
  
        try (FileWriter file = new FileWriter("data/instruments.json")) { 
            file.write(instrumentDetails.toJSONString()); 
            file.flush(); 
        } catch (Exception e) { 
            e.printStackTrace(); 
        } 
    } 
  
    public static ElectricGuitar loadFromJSON() { 
        JSONParser parser = new JSONParser(); 
        try (FileReader reader = new FileReader("data/instruments.json")) { 
            JSONObject obj = (JSONObject) parser.parse(reader); 
            String name = (String) obj.get("name"); 
            boolean powerStatus = (Boolean) obj.get("powerStatus"); 
            boolean playing = (Boolean) obj.get("playing"); 
  
            ElectricGuitar guitar = new ElectricGuitar(name); 
            if (powerStatus) guitar.turnOn(); 
            if (playing) guitar.play(); 
            return guitar; 
        } catch (Exception e) { 
            e.printStackTrace(); 
        } 
        return new ElectricGuitar("Electric Guitar"); 
    } 
} 
  
5. MainApp.java 
import java.util.Scanner; 
  
public class MainApp { 
    public static void main(String[] args) { 
        ElectricGuitar guitar = ElectricGuitar.loadFromJSON(); 
        Scanner scanner = new Scanner(System.in); 
  
        while (true) { 
            System.out.println("\nAlat Musik: " + guitar.name); 
            System.out.println("1. Nyalakan"); 
            System.out.println("2. Matikan"); 
            System.out.println("3. Mainkan"); 
            System.out.println("4. Keluar"); 
            System.out.print("Pilih: "); 
            int pilihan = scanner.nextInt(); 
  
            switch (pilihan) {

<!-- page 14 -->
13 
 
                case 1: 
                    guitar.turnOn(); 
                    break; 
                case 2: 
                    guitar.turnOff(); 
                    break; 
                case 3: 
                    guitar.play(); 
                    break; 
                case 4: 
                    System.exit(0); 
            } 
        } 
    } 
} 
  
  
  
Kesimpulan 
Pada praktik ini, mahasiswa diajarkan cara mengimplementasikan pewarisan ganda 
menggunakan teknik mixin, serta cara menyimpan dan mengambil data menggunakan 
file JSON. Program berhasil menggabungkan dua kelas (Instrument dan 
ElectronicDevice) dan memastikan bahwa instrumen hanya bisa dimainkan saat 
perangkat dinyalakan.
