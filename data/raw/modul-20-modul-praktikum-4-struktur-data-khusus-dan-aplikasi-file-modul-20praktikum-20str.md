---
source: moodle-prac.labsi.web.id/course-20/modul-praktikum-4-struktur-data-khusus-dan-aplikasi-file-Modul_20Praktikum_20Struktur_20Data_202025-36-45.pdf
type: modul
course_id: 20
title: modul-praktikum-4-struktur-data-khusus-dan-aplikasi-file-Modul_20Praktikum_20Struktur_20Data_202025-36-45
pages: 10
---

# modul-praktikum-4-struktur-data-khusus-dan-aplikasi-file-Modul_20Praktikum_20Struktur_20Data_202025-36-45

<!-- page 1 -->
31 
 
 
Modul praktikum 4 : struktur data khusus 
dan aplikasi 
Deskripsi Pertemuan 
Pada pertemuan ini, mahasiswa akan mempelajari dan mengimplementasikan struktur 
data khusus yang sering digunakan dalam pemrograman tingkat lanjut, seperti graph, 
defaultdict, dan Counter, serta memahami cara penggunaannya dalam skenario dunia 
nyata. 
Studi kasus pertama akan fokus pada implementasi algoritma Dijkstra untuk mencari jalur 
terpendek pada sebuah graph. Mahasiswa akan merepresentasikan graph menggunakan 
adjacency matrix atau adjacency list dan menyimpan data graph dalam format XML. 
Selain itu, mahasiswa diharapkan dapat menggunakan algoritma traversal, seperti DFS 
atau BFS, untuk memahami lebih dalam struktur data graph dan perannya dalam 
optimisasi pencarian jalur. 
Studi kasus kedua berfokus pada analisis sentimen pada kumpulan tweet. Mahasiswa 
akan menggunakan Counter untuk menghitung frekuensi kata-kata positif dan negatif, 
serta defaultdict untuk mengelompokkan tweet berdasarkan sentimen (positif atau 
negatif). Data tweet akan disimpan dalam format JSON, dan mahasiswa diharapkan 
secara mandiri membuat struktur JSON yang sesuai untuk penyimpanan dan pemrosesan 
data. 
Melalui kedua studi kasus ini, mahasiswa akan memahami penggunaan struktur data 
khusus serta penerapannya dalam pengolahan data berbasis file, baik dalam format XML 
maupun JSON.

<!-- page 2 -->
32 
 
Syarat Kompetensi 
Memahami penggunaan struktur data khusus seperti defaultdict, OrderedDict, Counter, 
dan graph. 
Standar Kompetensi 
1. Mampu menggunakan defaultdict untuk membuat dictionary dengan nilai default 
yang ditentukan. 
2. Mampu menggunakan OrderedDict untuk mempertahankan urutan penambahan 
key-value pair. 
3. Mampu menggunakan Counter untuk menghitung frekuensi elemen dalam sebuah 
iterable. 
4. Mampu merepresentasikan graph menggunakan adjacency matrix atau adjacency 
list. 
5. Mampu menerapkan algoritma traversal pada graph (misal: DFS, BFS). 
Dasar Teori 
Dalam pengembangan aplikasi yang membutuhkan manajemen data kompleks, struktur 
data khusus memainkan peran penting dalam optimisasi penyimpanan, pemrosesan, dan 
akses data. Pada pertemuan ini, akan dibahas dua struktur data khusus, yaitu graph untuk 
representasi jaringan data dan struktur data berbasis dictionary seperti Counter dan 
defaultdict. Pemahaman terhadap struktur ini sangat relevan dalam menyelesaikan 
masalah dunia nyata, seperti pencarian jalur terpendek dan analisis sentimen. 
Graph dan Algoritma Dijkstra 
Graph adalah struktur data yang merepresentasikan himpunan node (simpul) dan edge 
(sisi) yang menghubungkan simpul-simpul tersebut. Graph digunakan secara luas dalam 
berbagai aplikasi, seperti jaringan sosial, rute transportasi, dan sistem telekomunikasi. 
Dua bentuk umum representasi graph adalah adjacency matrix dan adjacency list. 
1. Adjacency Matrix: Sebuah matriks 2D yang menunjukkan apakah dua simpul 
terhubung, dan jika ya, mencatat bobot dari koneksi tersebut. 
2. Adjacency List: Sebuah daftar yang menyimpan node serta simpul-simpul yang 
terhubung dengannya. 
Algoritma Dijkstra adalah algoritma terkenal yang digunakan untuk mencari jalur 
terpendek dari satu simpul ke simpul lainnya dalam graph berbobot. Algoritma ini sering 
digunakan dalam aplikasi routing jaringan komputer atau navigasi. 
Algoritma Traversal pada Graph (DFS dan BFS) 
Traversal merupakan proses mengunjungi semua simpul dalam graph dengan pola 
tertentu. Algoritma traversal yang umum adalah:

<!-- page 3 -->
33 
 
1. Depth-First Search (DFS): Menelusuri graph dengan cara menyusuri simpul sejauh 
mungkin sebelum mundur ke simpul sebelumnya. 
2. Breadth-First Search (BFS): Menelusuri graph lapis demi lapis, dimulai dari simpul 
terdekat. 
Pemahaman traversal ini tidak hanya berguna untuk eksplorasi graph, tetapi juga penting 
dalam berbagai aplikasi seperti menemukan connected components, atau menguji graph 
apakah terhubung. 
Counter dan defaultdict 
Dalam aplikasi pengolahan data, terutama pada kumpulan data besar seperti teks, 
dictionary yang lebih fleksibel dan efisien sangat berguna. Python menyediakan beberapa 
struktur data khusus dalam modul collections, di antaranya Counter dan 
defaultdict. 
1. Counter: Merupakan subclass dari dict yang digunakan untuk menghitung 
kemunculan elemen dalam sebuah iterable. Dalam konteks analisis sentimen, 
Counter dapat digunakan untuk menghitung frekuensi kemunculan kata positif dan 
negatif dalam tweet. 
2. defaultdict: Sebuah subclass dari dict yang secara otomatis memberikan nilai 
default jika kunci yang diakses tidak ada. Ini sangat berguna untuk mengelompokkan 
data, misalnya, mengelompokkan tweet berdasarkan sentimen (positif atau negatif) 
tanpa harus melakukan pengecekan keberadaan kunci. 
Penyimpanan Data dengan XML dan JSON 
Penyimpanan data dalam format terstruktur penting untuk mempermudah akses dan 
manipulasi data dalam aplikasi. Dua format yang dibahas dalam pertemuan ini adalah 
XML dan JSON. 
1. XML (eXtensible Markup Language): Digunakan untuk menyimpan data dalam 
struktur hierarki dan banyak digunakan dalam aplikasi berbasis web. Dalam studi 
kasus pertama, data graph akan disimpan dalam file XML, di mana simpul dan koneksi 
antar simpul akan direpresentasikan dalam elemen-elemen XML. 
2. JSON (JavaScript Object Notation): Format yang lebih ringan dan umum digunakan 
untuk pertukaran data, terutama dalam pengembangan web. Dalam studi kasus 
kedua, data tweet akan disimpan dalam file JSON, dengan penggunaan defaultdict 
untuk mengelompokkan tweet berdasarkan sentimen, dan Counter untuk 
menghitung frekuensi kemunculan kata. 
Hubungan dengan Syarat Kompetensi dan Standar Kompetensi 
Studi kasus dalam pertemuan ini erat kaitannya dengan syarat dan standar kompetensi: 
1. Penggunaan defaultdict dan Counter: Mampu menggunakan defaultdict untuk 
memberikan nilai default secara otomatis, sesuai dengan syarat kompetensi, dan 
menggunakan Counter untuk menghitung kemunculan kata dalam data teks.

<!-- page 4 -->
34 
 
2. Graph: Mahasiswa akan mampu merepresentasikan graph menggunakan adjacency 
matrix atau adjacency list, serta menerapkan algoritma Dijkstra dan traversal graph 
(DFS dan BFS) untuk penyelesaian masalah, sesuai standar kompetensi. 
3. Penyimpanan Data: Mahasiswa akan belajar menggunakan format XML untuk 
penyimpanan data graph dan JSON untuk data teks (tweet), yang memperkaya 
wawasan mereka dalam manajemen data menggunakan struktur data khusus. 
Praktikum Tertuntun - Kasus 1 : Implementasi Algoritma Dijkstra untuk 
Mencari Jalur Terpendek pada Graph 
Tahap Persiapan 
Pada tahap persiapan, Anda akan mempelajari konsep dasar graph, algoritma Dijkstra, 
dan cara merepresentasikan graph dalam format adjacency list atau adjacency matrix. 
Selain itu, Anda akan mempersiapkan file XML untuk menyimpan data graph, sehingga 
Anda juga perlu memahami dasar penyimpanan dan pengambilan data dari file XML di 
Python. 
Persiapan: 
1. Instalasi pustaka yang diperlukan 
pip install xml.etree.ElementTree 
  
2. Siapkan data graph berbobot dalam format adjacency list atau adjacency matrix. 
Anda juga bisa mulai dengan graph kecil untuk memahami cara kerja algoritma 
Dijkstra. 
Langkah-Langkah Algoritma 
Algoritma Dijkstra bekerja sebagai berikut: 
1. Inisialisasi jarak dari node awal ke semua node lainnya dengan ∞ (tak terhingga), 
kecuali node awal yang bernilai 0. 
2. Pilih node yang belum dikunjungi dengan jarak terkecil, tandai sebagai dikunjungi. 
3. Perbarui jarak tetangga-tetangganya: jika jarak baru lebih pendek dari jarak saat ini, 
perbarui jarak tersebut. 
4. Ulangi langkah 2-3 hingga semua node telah dikunjungi atau jarak terpendek ke node 
tujuan ditemukan. 
Decomposisi Kasus 1 Menjadi Unit Fungsi dan Unit Variabel 
Fungsi-fungsi utama:

<!-- page 5 -->
35 
 
1. read_graph_from_xml(filename): Membaca file XML dan mengubahnya menjadi 
representasi graph berbasis adjacency list. 
2. dijkstra(graph, start_node): Mengimplementasikan algoritma Dijkstra untuk 
mencari jalur terpendek dari start_node ke semua node lainnya. 
3. update_distances(graph, distances, visited, current_node): Memperbarui jarak 
node tetangga yang belum dikunjungi berdasarkan jarak terkini. 
4. get_shortest_path(distances, target_node): Mengembalikan jalur terpendek ke 
target_node dari node awal. 
5. write_shortest_path_to_xml(path, filename): Menyimpan jalur terpendek yang 
ditemukan ke file XML. 
Variabel utama: 
1. graph: Representasi adjacency list dari graph. 
2. distances: Dictionary yang menyimpan jarak terkecil dari node awal ke node 
lainnya. 
3. visited: Set node yang sudah dikunjungi. 
4. current_node: Node yang saat ini sedang diproses dalam algoritma Dijkstra. 
5. path: Jalur terpendek yang ditemukan. 
Struktur Directory dan File 
Buat struktur direktori sebagai berikut: 
/praktikum_dijkstra 
    /data 
        graph.xml           # File XML yang menyimpan data graph 
        shortest_path.xml    # File XML untuk menyimpan jalur terpendek 
    main.py                 # Program utama 
    dijkstra.py             # Implementasi algoritma Dijkstra dan fungsi pembantu 
    xml_utils.py            # Fungsi-fungsi untuk membaca/menulis file XML 
  
  
Rancangan Struktur JSON 
File graph.xml akan merepresentasikan graph dalam format adjacency list sebagai 
berikut: 
<graph> 
  <node id="A"> 
    <edge to="B" weight="4"/> 
    <edge to="C" weight="2"/> 
  </node> 
  <node id="B"> 
    <edge to="C" weight="5"/> 
    <edge to="D" weight="10"/> 
  </node> 
  <node id="C"> 
    <edge to="D" weight="3"/>

<!-- page 6 -->
36 
 
  </node> 
  <node id="D"> 
    <!-- Node tujuan tidak perlu ada edge keluar --> 
  </node> 
</graph> 
  
  
Implementasi Tiap Unit dengan Bahasa Python 
xml_utils.py - Fungsi untuk membaca dan menulis file XML: 
import xml.etree.ElementTree as ET 
  
def read_graph_from_xml(filename): 
    tree = ET.parse(filename) 
    root = tree.getroot() 
    graph = {} 
    for node in root.findall('node'): 
        node_id = node.get('id') 
        edges = {} 
        for edge in node.findall('edge'): 
            edges[edge.get('to')] = int(edge.get('weight')) 
        graph[node_id] = edges 
    return graph 
  
def write_shortest_path_to_xml(path, filename): 
    root = ET.Element("shortest_path") 
    for node in path: 
        ET.SubElement(root, "node", id=node) 
    tree = ET.ElementTree(root) 
    tree.write(filename) 
  
dijkstra.py - Algoritma Dijkstra: 
import heapq 
  
def dijkstra(graph, start_node): 
    distances = {node: float('infinity') for node in graph} 
    distances[start_node] = 0 
    visited = set() 
    priority_queue = [(0, start_node)] 
     
    while priority_queue: 
        current_distance, current_node = heapq.heappop(priority_queue) 
         
        if current_node in visited: 
            continue 
        visited.add(current_node) 
         
        for neighbor, weight in graph[current_node].items(): 
            distance = current_distance + weight 
            if distance < distances[neighbor]: 
                distances[neighbor] = distance 
                heapq.heappush(priority_queue, (distance, neighbor)) 
     
    return distances 
  
def get_shortest_path(distances, target_node): 
    path = [] 
    current_node = target_node 
    while current_node:

<!-- page 7 -->
37 
 
        path.append(current_node) 
        current_node = distances.get(current_node) 
    return path[::-1] 
  
  
  
Integrasi Program 
Program utama akan membaca graph dari file XML, menjalankan algoritma Dijkstra, 
dan menyimpan jalur terpendek ke file XML. 
main.py: 
from dijkstra import dijkstra, get_shortest_path 
from xml_utils import read_graph_from_xml, write_shortest_path_to_xml 
  
def main(): 
    graph = read_graph_from_xml('data/graph.xml') 
    start_node = 'A' 
    distances = dijkstra(graph, start_node) 
    target_node = 'D' 
     
    path = get_shortest_path(distances, target_node) 
    write_shortest_path_to_xml(path, 'data/shortest_path.xml') 
    print(f"Jalur terpendek dari {start_node} ke {target_node} telah disimpan di 
'data/shortest_path.xml'.") 
  
if __name__ == "__main__": 
    main() 
  
  
Code Program Lengkap 
File utama: 
 
# xml_utils.py, dijkstra.py, main.py sudah diintegrasikan di langkah sebelumnya 
  
 
Pada akhir praktikum, Anda telah berhasil mengimplementasikan algoritma Dijkstra, 
membaca dan menulis file XML untuk representasi graph, serta menggabungkan semua 
komponen menjadi program yang utuh. 
Praktikum Mandiri – Kasus 2 :  Analisis Sentimen pada Kumpulan Tweet 
menggunakan Counter dan defaultdict 
Langkah-Langkah Algoritma 
Algoritma untuk menganalisis sentimen pada kumpulan tweet menggunakan Counter 
dan defaultdict melibatkan langkah-langkah berikut:

<!-- page 8 -->
38 
 
1. Persiapan Dataset: Siapkan kumpulan tweet yang berisi teks tweet, label sentimen 
(positif atau negatif), dan token kata-kata yang ingin dihitung frekuensinya. 
2. Inisialisasi defaultdict untuk Klasifikasi Tweet: Gunakan defaultdict untuk 
mengelompokkan tweet berdasarkan label sentimen (positif atau negatif). 
3. Penghitungan Frekuensi Kata: Gunakan Counter untuk menghitung frekuensi 
kemunculan kata-kata positif dan negatif pada tweet. 
4. Pengelompokan Tweet Berdasarkan Sentimen: Gunakan defaultdict untuk 
mengelompokkan tweet berdasarkan sentimen dan menyimpannya dalam format 
JSON. 
5. Simpan Hasil Analisis ke File: Hasil analisis berupa kumpulan tweet yang telah 
diklasifikasikan ke dalam sentimen positif dan negatif, serta penghitungan frekuensi 
kata akan disimpan dalam file JSON. 
Decomposisi Kasus 2 Menjadi Unit Fungsi dan Unit Variabel 
Fungsi-fungsi utama: 
1. read_tweets_from_json(filename): Membaca kumpulan tweet dari file JSON. 
2. group_tweets_by_sentiment(tweets): Mengelompokkan tweet ke dalam defaultdict 
berdasarkan sentimen. 
3. count_word_frequencies(tweets, 
sentiment): 
Menggunakan 
Counter 
untuk 
menghitung frekuensi kata pada tweet dengan sentimen tertentu. 
4. save_results_to_json(results, filename): Menyimpan hasil pengelompokan tweet 
dan penghitungan frekuensi kata ke file JSON. 
Variabel utama: 
1. tweets: Daftar yang berisi tweet dengan sentimen dan teks tweet. 
2. sentiment_dict: Dictionary yang mengelompokkan tweet berdasarkan sentimen, 
menggunakan defaultdict. 
3. word_frequencies: Dictionary yang menyimpan hasil penghitungan frekuensi kata-
kata dalam tweet, menggunakan Counter. 
4. results: Struktur data yang menyimpan tweet yang telah dikelompokkan serta 
frekuensi kata. 
Rancangan Struktur XML 
File tweets.json akan menyimpan kumpulan tweet dan sentimen yang menyertainya. 
Formatnya akan mengikuti struktur sebagai berikut: 
{ 
  "tweets": [ 
    { 
      "text": "I love the new phone, it's amazing!",

<!-- page 9 -->
39 
 
      "sentiment": "positive" 
    }, 
    { 
      "text": "The weather today is terrible.", 
      "sentiment": "negative" 
    }, 
    { 
      "text": "Great service and friendly staff.", 
      "sentiment": "positive" 
    }, 
    { 
      "text": "I'm so disappointed with the delivery delay.", 
      "sentiment": "negative" 
    } 
  ] 
} 
  
Struktur JSON ini mengandung kumpulan tweet yang akan dianalisis. Masing-masing 
tweet terdiri dari dua kunci: text untuk teks tweet dan sentiment untuk label sentimen 
(positif atau negatif). 
Struktur JSON untuk hasil analisis: Setelah pengelompokan tweet dan penghitungan 
frekuensi kata, hasil analisis akan disimpan dalam file analysis_results.json dengan 
format sebagai berikut: 
{ 
  "grouped_tweets": { 
    "positive": [ 
      "I love the new phone, it's amazing!", 
      "Great service and friendly staff." 
    ], 
    "negative": [ 
      "The weather today is terrible.", 
      "I'm so disappointed with the delivery delay." 
    ] 
  }, 
  "word_frequencies": { 
    "positive": { 
      "love": 1, 
      "new": 1, 
      "phone": 1, 
      "amazing": 1, 
      "great": 1, 
      "service": 1, 
      "friendly": 1, 
      "staff": 1 
    }, 
    "negative": { 
      "weather": 1, 
      "today": 1, 
      "terrible": 1, 
      "disappointed": 1, 
      "delivery": 1, 
      "delay": 1 
    } 
  } 
}

<!-- page 10 -->
40 
 
  
Struktur ini menyimpan hasil analisis sentimen, dengan tweet yang dikelompokkan 
berdasarkan sentimen dan frekuensi kata dalam setiap kelompok. 
Tugas Laporan Praktikum 
1. Elaborasi Pemahaman: Jelaskan secara rinci perbedaan antara penggunaan Counter 
dan defaultdict dalam analisis sentimen pada kumpulan tweet. Sertakan contoh 
skenario penggunaan dari masing-masing struktur data tersebut dalam 
menyelesaikan masalah pemrosesan data. 
2. Studi Kasus Pemecahan Masalah: Berikan kumpulan tweet tambahan berikut ini: 
[  {"text": "I'm not happy with the product quality", "sentiment": "negative"},  {"text": 
"Amazing experience, the team is very professional!", "sentiment": "positive"},  {"text": 
"The support is unresponsive and slow.", "sentiment": "negative"},  {"text": "Fast delivery 
and excellent customer service.", "sentiment": "positive"}] 
  
  
  
Gunakan algoritma DFS untuk menelusuri kumpulan tweet yang disimpan dalam graph 
dengan representasi adjacency list. Anggap setiap tweet adalah node, dan hubungkan 
node yang memiliki kata-kata umum (misal: dua tweet yang sama-sama mengandung 
kata "delivery" akan dihubungkan). Implementasikan algoritma DFS untuk menelusuri 
jaringan tweet ini dan temukan kluster-kluster tweet yang saling terkait berdasarkan kata-
kata yang umum.
