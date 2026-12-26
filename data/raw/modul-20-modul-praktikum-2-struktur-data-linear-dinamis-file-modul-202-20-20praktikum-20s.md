---
source: moodle-prac.labsi.web.id/course-20/modul-praktikum-2-struktur-data-linear-dinamis-file-Modul_202_20-_20Praktikum_20Struktur_20Data_202025.pdf
type: modul
course_id: 20
title: modul-praktikum-2-struktur-data-linear-dinamis-file-Modul_202_20-_20Praktikum_20Struktur_20Data_202025
pages: 10
---

# modul-praktikum-2-struktur-data-linear-dinamis-file-Modul_202_20-_20Praktikum_20Struktur_20Data_202025

<!-- page 1 -->
1

<!-- page 2 -->
1 
 
 
Modul Praktikum 2 : Strukturn Data Linear 
Dinamis 
Deskripsi Pertemuan 
Pada Modul Praktikum 2: Struktur Data Linear Dinamis, mahasiswa akan mendalami 
konsep dan penerapan struktur data stack, queue, dan linked list dalam konteks 
pemrograman. Pertemuan ini akan berfokus pada dua studi kasus utama: 
Studi 
Kasus 
1: 
Kalkulator 
Postfix 
menggunakan 
Stack 
Mahasiswa 
akan 
mengimplementasikan kalkulator postfix yang memanfaatkan struktur data stack. 
Algoritma postfix akan dipilih karena lebih efisien dalam hal evaluasi ekspresi aritmatika 
dibandingkan infix. Mahasiswa akan memahami cara kerja stack dalam melakukan 
operasi push dan pop untuk mengelola operator dan operand. Sebagai bagian dari 
pengelolaan data, hasil ekspresi akan disimpan dan diambil dari file XML, sehingga 
mahasiswa juga akan diperkenalkan pada cara menyimpan dan membaca data 
menggunakan format XML. 
Studi Kasus 2: Pengelolaan Perpustakaan menggunakan Linked List Mahasiswa akan 
membuat program pengelolaan perpustakaan sederhana dengan menggunakan linked 
list. Setiap buku akan memiliki atribut seperti judul, penulis, dan tahun terbit, dan data 
tersebut akan dikelola secara dinamis dengan linked list. Selain itu, mahasiswa diwajibkan 
untuk menggunakan format JSON dalam menyimpan dan memuat data buku, sehingga 
mereka juga akan belajar tentang serialisasi dan deserialisasi data dalam format JSON. 
Melalui pertemuan ini, mahasiswa akan mengembangkan keterampilan penting dalam 
menggunakan dan membandingkan struktur data linear dinamis, serta memahami 
perbedaan efisiensi antara penggunaan array dan linked list.

<!-- page 3 -->
2 
 
Syarat Kompetensi 
Memahami konsep linked list, stack, dan queue, serta penerapannya dalam berbagai 
situasi. 
Standar Kompetensi 
1. Mampu mengimplementasikan operasi push, pop, dan peek pada stack 
menggunakan linked list. 
2. Mampu mengimplementasikan operasi enqueue, dequeue, dan peek pada queue 
menggunakan linked list. 
3. Mampu menganalisis perbedaan implementasi stack dan queue menggunakan array 
dan linked list dalam hal efisiensi ruang dan waktu. 
Dasar Teori 
Struktur data adalah cara penyimpanan dan pengorganisasian data agar dapat diakses 
dan dimodifikasi dengan efisien. Dalam konteks pemrograman, struktur data linear 
dinamis seperti Stack, Queue, dan Linked List sangat penting karena memungkinkan 
pengelolaan data secara dinamis, artinya ukuran dari struktur data dapat berubah sesuai 
kebutuhan saat runtime. 
Stack 
Stack adalah struktur data yang mengikuti prinsip LIFO (Last In, First Out), di mana 
elemen terakhir yang ditambahkan adalah elemen pertama yang akan diambil. Operasi 
dasar yang umum pada stack adalah: 
1. Push: Menambahkan elemen ke puncak stack. 
2. Pop: Menghapus elemen dari puncak stack. 
3. Peek: Melihat elemen yang berada di puncak stack tanpa menghapusnya. 
Dalam studi kasus 1, stack digunakan untuk mengimplementasikan kalkulator postfix. 
Kalkulator postfix memproses ekspresi aritmatika tanpa menggunakan tanda kurung, di 
mana operator ditempatkan setelah operand. Setiap operand akan dimasukkan ke dalam 
stack, dan ketika operator ditemukan, operasi dilakukan pada operand yang diambil dari 
stack. Operasi push dan pop pada stack sangat efisien dalam proses ini. 
Dalam hal penyimpanan data, hasil dari perhitungan ekspresi akan disimpan dalam 
format XML, yang merupakan format penyimpanan data berbasis teks yang mudah 
diintegrasikan dengan berbagai sistem. 
Queue 
Queue adalah struktur data yang mengikuti prinsip FIFO (First In, First Out), di mana 
elemen pertama yang masuk adalah elemen pertama yang keluar. Operasi dasar yang 
umum pada queue adalah: 
1. Enqueue: Menambahkan elemen ke ujung antrian.

<!-- page 4 -->
3 
 
2. Dequeue: Menghapus elemen dari depan antrian. 
3. Peek: Melihat elemen yang berada di depan antrian tanpa menghapusnya. 
Queue tidak secara langsung digunakan dalam studi kasus di modul ini, namun 
pemahaman tentang antrian diperlukan untuk mengembangkan kemampuan analisis 
mahasiswa terkait perbandingan efisiensi antara stack dan queue, terutama saat 
diimplementasikan menggunakan array atau linked list. Mahasiswa akan diajak untuk 
membandingkan bagaimana kedua struktur data ini berperilaku dalam hal penggunaan 
memori dan waktu eksekusi dalam skenario yang berbeda. 
Linked List 
Linked list adalah struktur data linear yang terdiri dari node, di mana setiap node berisi 
data dan pointer yang menunjuk ke node berikutnya. Linked list memungkinkan 
penambahan dan penghapusan elemen dengan lebih fleksibel dibandingkan array, karena 
ukuran linked list tidak tetap dan dapat berubah seiring waktu. Ada beberapa jenis linked 
list, di antaranya: 
1. Singly Linked List: Setiap node hanya memiliki pointer ke node berikutnya. 
2. Doubly Linked List: Setiap node memiliki dua pointer, satu ke node sebelumnya dan 
satu ke node berikutnya. 
Pada studi kasus 2, linked list digunakan untuk mengelola perpustakaan sederhana. 
Setiap buku akan diwakili oleh sebuah node dalam linked list yang berisi informasi tentang 
judul buku, penulis, dan tahun terbit. Linked list dipilih karena kemampuannya untuk 
menangani penambahan dan penghapusan buku secara dinamis, tanpa perlu 
mengalokasikan memori tambahan seperti halnya array. Data buku yang dikelola akan 
disimpan dalam format JSON, yang merupakan format penyimpanan data berbasis teks 
yang ringan dan mudah diinterpretasikan oleh manusia maupun mesin. 
Perbandingan Implementasi: Linked List vs Array 
Mahasiswa juga akan diajak untuk menganalisis perbedaan antara implementasi stack 
dan queue menggunakan array dan linked list. Dalam konteks ini, ada beberapa poin 
perbandingan yang harus diperhatikan: 
1. Efisiensi Ruang: Array memiliki ukuran yang tetap, sehingga meskipun terdapat 
ruang yang tidak digunakan, memori tetap teralokasi. Sebaliknya, linked list hanya 
mengalokasikan memori sesuai kebutuhan. 
2. Efisiensi Waktu: Operasi penambahan dan penghapusan elemen pada array 
memerlukan pemindahan elemen lain untuk menjaga urutan, sedangkan pada linked 
list, operasi ini dapat dilakukan dengan lebih cepat asalkan pointer diatur dengan 
benar. 
Pemahaman tentang perbedaan ini akan memperkaya kemampuan mahasiswa dalam 
memilih struktur data yang tepat sesuai kebutuhan aplikasi.

<!-- page 5 -->
4 
 
Dasar teori ini memberikan pondasi bagi mahasiswa untuk mengerti bagaimana struktur 
data stack, queue, dan linked list diterapkan dalam studi kasus yang diberikan, serta 
bagaimana mereka dapat menganalisis efisiensi implementasi berbagai struktur data 
tersebut. 
Praktikum Tertuntun : Kalkulator Postfix Menggunakan Stack 
Tahap Persiapan 
Pada tahap ini, mahasiswa harus mempersiapkan lingkungan pemrograman Python dan 
memastikan mereka memahami konsep dasar stack serta cara kerja kalkulator postfix. 
Mahasiswa juga harus memahami format XML, karena hasil perhitungan postfix akan 
disimpan dan dibaca dari file XML. 
Langkah persiapan: 
a. Instal Python versi terbaru jika belum terinstal. 
b. Instal library XML (xml.etree.ElementTree) yang akan digunakan untuk 
mengelola penyimpanan hasil dalam XML. 
c. Pastikan mahasiswa memahami operasi dasar pada stack (push, pop, peek) dan 
format postfix. 
Langkah-Langkah Algoritma 
Algoritma untuk kalkulator postfix yang menggunakan stack dapat diuraikan sebagai 
berikut: 
1. Inisialisasi sebuah stack kosong. 
2. Baca ekspresi postfix satu persatu dari kiri ke kanan. 
3. Jika elemen yang dibaca adalah operand (angka), masukkan ke dalam stack. 
4. Jika elemen yang dibaca adalah operator: 
a. Ambil dua operand dari stack. 
b. Lakukan operasi aritmatika sesuai operator tersebut. 
c. Masukkan hasil operasi kembali ke dalam stack. 
5. Setelah seluruh ekspresi dibaca, elemen terakhir dalam stack adalah hasil 
perhitungan. 
6. Simpan hasil perhitungan dalam file XML. 
Decomposisi Kasus 1 menjadi Unit Fungsi dan Unit Variabel 
Unit Fungsi: 
1. push(stack, element) – Menambahkan elemen ke dalam stack. 
2. pop(stack) – Menghapus dan mengembalikan elemen dari puncak stack. 
3. peek(stack) – Mengembalikan elemen dari puncak stack tanpa menghapusnya.

<!-- page 6 -->
5 
 
4. evaluate_postfix(expression) – Menghitung nilai ekspresi postfix yang 
diberikan. 
5. save_to_xml(result, filename) – Menyimpan hasil perhitungan ke file XML. 
6. read_from_xml(filename) – Mem baca hasil perhitungan dari file XML. 
Unit Variabel: 
1. stack[]: Menyimpan operand dan hasil sementara selama evaluasi postfix. 
2. expression[] : Menyimpan ekspresi postfix yang akan dievaluasi. 
3. operand1, operand2 : Variabel sementara untuk menyimpan operand saat 
melakukan operasi aritmatika. 
4. result: Menyimpan hasil akhir dari perhitungan postfix. 
Struktur Directory dan File 
Struktur direktori dan file yang direkomendasikan untuk proyek ini adalah sebagai 
berikut: 
postfix_calculator/ 
│ 
├── postfix_calculator.py  # File utama program kalkulator postfix 
├── utils.py               # Berisi fungsi pendukung seperti penyimpanan XML 
└── results.xml            # File untuk menyimpan hasil perhitungan 
  
  
Rancangan Struktur XML 
Hasil perhitungan akan disimpan dalam file XML dengan struktur berikut: 
<calculations> 
    <calculation> 
        <expression>3 4 + 2 * 7 /</expression> 
        <result>2.0</result> 
    </calculation> 
</calculations> 
  
  
a. Elemen <expression> menyimpan ekspresi postfix. 
b. Elemen <result> menyimpan hasil perhitungan ekspresi tersebut. 
Implementasi Tiap Unit dengan Bahasa Python 
a. Implementasi Operasi Stack: 
def push(stack, element): 
    stack.append(element) 
  
def pop(stack): 
    if len(stack) == 0: 
        raise IndexError("pop from empty stack") 
    return stack.pop()

<!-- page 7 -->
6 
 
  
def peek(stack): 
    if len(stack) == 0: 
        raise IndexError("peek from empty stack") 
    return stack[-1] 
  
  
b. Evaluasi Postfix: 
def evaluate_postfix(expression): 
    stack = [] 
    for char in expression.split(): 
        if char.isdigit(): 
            push(stack, int(char)) 
        else: 
            operand2 = pop(stack) 
            operand1 = pop(stack) 
            if char == '+': 
                push(stack, operand1 + operand2) 
            elif char == '-': 
                push(stack, operand1 - operand2) 
            elif char == '*': 
                push(stack, operand1 * operand2) 
            elif char == '/': 
                push(stack, operand1 / operand2) 
    return pop(stack) 
  
c. Penyimpanan Hasil ke XML: 
import xml.etree.ElementTree as ET 
  
def save_to_xml(result, expression, filename='results.xml'): 
    tree = ET.ElementTree() 
    root = ET.Element("calculations") 
     
    calculation = ET.Element("calculation") 
    expr_elem = ET.Element("expression") 
    expr_elem.text = expression 
    result_elem = ET.Element("result") 
    result_elem.text = str(result) 
  
    calculation.append(expr_elem) 
    calculation.append(result_elem) 
    root.append(calculation) 
  
    tree._setroot(root) 
    tree.write(filename) 
 
d. Membaca Hasil dari XML: 
def read_from_xml(filename='results.xml'): 
    tree = ET.parse(filename) 
    root = tree.getroot() 
    for calc in root.findall('calculation'): 
        expression = calc.find('expression').text 
        result = calc.find('result').text 
        print(f"Expression: {expression}, Result: {result}") 
  
e. Integrasi Program

<!-- page 8 -->
7 
 
Pada tahap ini, kita menggabungkan semua unit fungsi menjadi satu program utuh. 
from utils import push, pop, evaluate_postfix, save_to_xml, read_from_xml 
  
def main(): 
    expression = "3 4 + 2 * 7 /" 
    result = evaluate_postfix(expression) 
    print(f"Hasil dari ekspresi postfix '{expression}' adalah {result}") 
    save_to_xml(result, expression) 
    read_from_xml() 
  
if __name__ == "__main__": 
    main() 
  
f. Code Program Lengkap 
postfix_calculator.py: 
def push(stack, element): 
    stack.append(element) 
  
def pop(stack): 
    if len(stack) == 0: 
        raise IndexError("pop from empty stack") 
    return stack.pop() 
  
def evaluate_postfix(expression): 
    stack = [] 
    for char in expression.split(): 
        if char.isdigit(): 
            push(stack, int(char)) 
        else: 
            operand2 = pop(stack) 
            operand1 = pop(stack) 
            if char == '+': 
                push(stack, operand1 + operand2) 
            elif char == '-': 
                push(stack, operand1 - operand2) 
            elif char == '*': 
                push(stack, operand1 * operand2) 
            elif char == '/': 
                push(stack, operand1 / operand2) 
    return pop(stack) 
  
import xml.etree.ElementTree as ET 
  
def save_to_xml(result, expression, filename='results.xml'): 
    tree = ET.ElementTree() 
    root = ET.Element("calculations") 
     
    calculation = ET.Element("calculation") 
    expr_elem = ET.Element("expression") 
    expr_elem.text = expression 
    result_elem = ET.Element("result") 
    result_elem.text = str(result) 
  
    calculation.append(expr_elem) 
    calculation.append(result_elem) 
    root.append(calculation) 
  
    tree._setroot(root) 
    tree.write(filename)

<!-- page 9 -->
8 
 
  
def read_from_xml(filename='results.xml'): 
    tree = ET.parse(filename) 
    root = tree.getroot() 
    for calc in root.findall('calculation'): 
        expression = calc.find('expression').text 
        result = calc.find('result').text 
        print(f"Expression: {expression}, Result: {result}") 
  
if __name__ == "__main__": 
    expression = "3 4 + 2 * 7 /" 
    result = evaluate_postfix(expression) 
    print(f"Hasil dari ekspresi postfix '{expression}' adalah {result}") 
    save_to_xml(result, expression) 
    read_from_xml() 
  
Praktikum Mandiri : Pengelolaan Perpustakaan Menggunakan Linked List 
Langkah-Langkah Algoritma 
Algoritma untuk mengelola perpustakaan sederhana menggunakan linked list 
melibatkan beberapa operasi dasar seperti penambahan, penghapusan, dan pencarian 
data buku (judul, penulis, tahun terbit). Algoritma ini dapat dijelaskan sebagai berikut: 
1. Inisialisasi linked list kosong untuk menyimpan buku. 
2. Tambahkan buku baru ke linked list: 
a. Buat node baru untuk menyimpan detail buku (judul, penulis, tahun terbit). 
b. Tambahkan node tersebut ke akhir linked list. 
3. Hapus buku dari linked list: 
a. Cari buku berdasarkan judul. 
b. Jika ditemukan, hapus node yang sesuai dari linked list. 
4. Tampilkan semua buku yang tersimpan di perpustakaan (traverse linked list). 
5. Cari buku tertentu berdasarkan judul dan tampilkan detailnya. 
6. Simpan data perpustakaan ke dalam file JSON untuk penyimpanan dan muat data 
dari file JSON saat program dimulai. 
Decomposisi Kasus 2 Menjadi Unit Fungsi dan Unit Variabel 
Unit Fungsi: 
1. add_book(title, author, year) – Menambahkan buku baru ke dalam linked 
list. 
2. remove_book(title) – Menghapus buku dari linked list berdasarkan judul. 
3. find_book(title) – Mencari buku berdasarkan judul. 
4. display_books() – Menampilkan semua buku yang ada di dalam linked list. 
5. save_to_json(filename) – Menyimpan data buku ke dalam file JSON.

<!-- page 10 -->
9 
 
6. load_from_json(filename) – Memuat data buku dari file JSON saat program 
dimulai. 
Unit Variabel: 
1. head: Menyimpan node pertama dalam linked list. 
2. current: Pointer untuk traversal linked list. 
3. title: Judul buku. 
4. author: Penulis buku. 
5. year: Tahun terbit buku. 
6. book_list[]: List yang menyimpan detail buku saat penyimpanan ke file JSON. 
Rancangan Struktur XML 
Data buku di perpustakaan akan disimpan dalam format JSON. Setiap buku akan diwakili 
sebagai objek JSON yang berisi informasi terkait buku tersebut. Struktur JSON dirancang 
sebagai berikut: 
 
{ 
  "library": [ 
    { 
      "title": "Python Programming", 
      "author": "John Doe", 
      "year": 2020 
    }, 
    { 
      "title": "Data Structures in Python", 
      "author": "Jane Smith", 
      "year": 2019 
    } 
  ] 
} 
 
  
Struktur JSON ini terdiri dari: 
1. Elemen library yang merupakan list dari objek buku. 
2. Setiap buku memiliki tiga atribut: 
a. title: Menyimpan judul buku. 
b. author: Menyimpan nama penulis. 
c. year: Menyimpan tahun terbit buku.
