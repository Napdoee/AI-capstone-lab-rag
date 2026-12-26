---
source: moodle-prac.labsi.web.id/course-45/modul-3-file-Modul_20Prak_20Algoritma_20Pemrograman-part-3.pdf
type: modul
course_id: 45
title: modul-3-file-Modul_20Prak_20Algoritma_20Pemrograman-part-3
pages: 13
---

# modul-3-file-Modul_20Prak_20Algoritma_20Pemrograman-part-3

<!-- page 1 -->
17 
 
 
Modul Praktikum 3: Analisis dan Verifikasi Algoritma: 
Pendekatan Matematika dan Pengujian Empiris 
Deskripsi Pertemuan 
Praktikum ini dirancang untuk membekali mahasiswa dengan keterampilan 
menganalisis dan memverifikasi algoritma secara formal dan empiris. Mahasiswa 
akan menerapkan konsep-konsep matematika dalam pemrograman seperti 
ekspresi, relasi rekursif, dan abstraksi tipe data, serta mengevaluasi efisiensi 
algoritma berdasarkan waktu eksekusi dan kompleksitas komputasional. 
Praktikum mencakup kegiatan perancangan algoritma, pembuktian kebenaran 
logis (invarian dan rekursi), serta eksperimen komputasi menggunakan Python 
untuk membandingkan performa algoritma. Dengan pendekatan ini, mahasiswa 
diharapkan mampu menilai efektivitas dan efisiensi algoritma secara menyeluruh, 
baik secara teoritis maupun praktis. 
Syarat Kompetensi 
Setelah mengikuti praktikum ini, mahasiswa diharapkan memiliki kompetensi 
sebagai berikut: 
1. Mahasiswa mampu memahami dan mengimplementasikan algoritma 
pengurutan (sorting) untuk mengatur data secara terstruktur dan efisien.

<!-- page 2 -->
18 
 
2. Mahasiswa mampu memahami dan mengimplementasikan algoritma 
pencarian (searching) untuk menemukan data secara cepat dan tepat 
dalam suatu struktur data. 
 
Standar Kompetensi 
Setelah menyelesaikan modul ini, mahasiswa diharapkan mencapai standar 
kompetensi minimal sebagai berikut: 
1. Mahasiswa mampu menerapkan konsep matematika secara tepat dalam 
pemrograman, termasuk penggunaan ekspresi, tipe data abstrak, relasi 
rekursif, serta melakukan penalaran formal terhadap efisiensi dan 
kebenaran algoritma. 
2. Mahasiswa mampu melakukan evaluasi efisiensi algoritma secara empiris 
melalui pengujian performa berbasis implementasi program. 
 
Dasar Teori 
1. Ekspresi dan Operasi Dasar dalam Pemrograman 
 
Ekspresi adalah kombinasi dari nilai, variabel, operator, dan fungsi yang 
menghasilkan suatu nilai. Dalam pemrograman, ekspresi digunakan dalam 
perhitungan dan logika pengambilan keputusan. 
Contoh (Python): 
 
# Ekspresi aritmetika 
x = 5 
y = 2 
hasil = x * y + 3  # ekspresi: 5 * 2 + 3 = 13 
 
# Ekspresi logika 
if x > 3 and y < 5: 
    print("Kondisi terpenuhi") 
 
 
2. Tipe Data Abstrak (ADT) 
 
 
ADT adalah model konseptual struktur data, mendefinisikan operasi-
operasi dasar yang dapat dilakukan tanpa memperhatikan detail implementasinya.

<!-- page 3 -->
19 
 
Contoh: Stack (tumpukan) 
Operasi utama: push (menambah), pop (menghapus), peek (melihat atas). 
Contoh kode: 
 
 
stack = [] 
stack.append(10)     # push 
stack.append(20) 
print(stack.pop())   # pop → 20 
 
Contoh lain: Queue, List, Tree, Graph. 
 
3. Rekursi dan Relasi Rekursif: 
Rekursi adalah teknik pemrograman di mana fungsi memanggil dirinya sendiri 
untuk menyelesaikan sub-masalah. Relasi rekursif digunakan untuk menyatakan 
waktu eksekusi secara matematis. 
Contoh: Faktorial: 
 
def faktorial(n): 
    if n == 0: 
        return 1 
    else: 
        return n * faktorial(n - 1) 
 
 
Relasi rekursifnya: 
T(n) = T(n-1) + 1 dengan basis kasus T(0) = 1. 
4. Analisis Kompleksitas Algoritma: 
Kompleksitas algoritma digunakan untuk memperkirakan efisiensi berdasarkan 
pertumbuhan waktu atau ruang memori saat input membesar. 
Big O (worst case), Omega (best case), Theta (average case). 
Contoh: 
Bubble Sort → O(n²)

<!-- page 4 -->
20 
 
Merge Sort → O(n log n) 
Linear Search → O(n) 
Binary Search → O(log n) 
 
5. Penalaran Formal tentang Kebenaran Algoritma 
Kebenaran algoritma dapat dibuktikan secara matematis, misalnya dengan 
induksi atau invarian loop. 
 
Contoh Invarian Loop: 
Algoritma pengurutan insertion sort mempertahankan bagian awal array dalam 
keadaan terurut setelah setiap iterasi. 
Pembuktian dilakukan dengan menunjukkan bahwa invarian tetap benar sebelum 
dan sesudah loop 
. 
6. Evaluasi Empiris Efisiensi Algoritma 
Selain analisis teoritis, mahasiswa dapat membandingkan waktu eksekusi nyata 
menggunakan program. 
 
Contoh (menggunakan modul time): 
 
import time 
 
start = time.time() 
bubble_sort(data) 
end = time.time() 
print("Waktu eksekusi:", end - start, "detik") 
 
 
7. Perbandingan Algoritma Berdasarkan Performanya 
Mahasiswa bisa membandingkan performa dua algoritma yang menyelesaikan 
tugas serupa, untuk ukuran input yang berbeda. 
Contoh Kasus:

<!-- page 5 -->
21 
 
Bubble Sort vs Merge Sort → hasil pengujian menunjukkan Merge Sort lebih efisien 
pada data besar. 
Linear Search vs Binary Search → Binary Search lebih cepat pada data terurut, tapi 
membutuhkan pra-pengurutan. 
 
 
Praktikum Tertuntun: Sistem Penilaian Mahasiswa 
1. Studi Kasus: Mencari Nilai Tertinggi Mahasiswa dalam Struktur Kelas 
Bertingkat 
Deskripsi Kasus: Dalam suatu program studi, mahasiswa dikelompokkan ke dalam 
kelas. Tiap kelas memiliki daftar nilai mahasiswa. Anda diminta membuat sistem 
untuk mencari nilai tertinggi dari seluruh mahasiswa, dengan: 
a. Setiap kelas direpresentasikan sebagai node pohon (misalnya kelas A, B, C), 
b. Setiap kelas bisa punya subkelas (misal: kelas A punya A1, A2), 
c. Sistem harus bisa mencari nilai tertinggi dari seluruh cabang. 
Program Python: 
Struktur Node Kelas 
class ClassNode: def init(self, name, student_scores=None): self.name = name 
self.student_scores = student_scores if student_scores else [] self.subclasses = [] 
 
def add_subclass(self, subclass_node): 
    self.subclasses.append(subclass_node) 
 
 
Penggunaan relasi rekursif untuk mencari nilai tertinggi antar kelas 
def find_max_score(class_node): if class_node is None: return float('-inf') 
 
# ⬇️ . Ekspresi matematika: mencari nilai maksimum dari daftar 
local_max = max(class_node.student_scores) if class_node.student_scores else 
float('-inf') 
 
# ⬇️ . Rekursif: cek juga nilai tertinggi di subkelas 
subclass_max = [find_max_score(sub) for sub in class_node.subclasses]

<!-- page 6 -->
22 
 
 
# ⬇️ . Konsep matematika: fungsi max mencari nilai terbesar dari semua 
return max([local_max] + subclass_max) 
 
 
Simulasi struktur kelas 
root = ClassNode("Kelas Induk", [78, 85]) kelas_A = ClassNode("Kelas A", [88, 91]) 
kelas_B = ClassNode("Kelas B", [75]) kelas_A1 = ClassNode("Subkelas A1", [92]) 
kelas_A2 = ClassNode("Subkelas A2", [84, 89]) 
 
Penggunaan tipe data abstrak (ADT): struktur tree berbasis ClassNode 
kelas_A.add_subclass(kelas_A1) 
kelas_A.add_subclass(kelas_A2) 
root.add_subclass(kelas_A) root.add_subclass(kelas_B) 
 
Eksekusi 
nilai_tertinggi = find_max_score(root) print("Nilai tertinggi dari seluruh 
mahasiswa:", nilai_tertinggi) 
Penjelasan dan Analisis Formal: 
1. Konsep Matematika: Digunakan fungsi max() untuk menemukan nilai 
tertinggi dari sekumpulan angka — operasi dasar dalam matematika. 
2. Ekspresi: 
max(class_node.student_scores) 
dan 
max([local_max] 
+ 
subclass_max) adalah ekspresi gabungan (nilai, operator, fungsi). 
3. Tipe Data Abstrak (ADT): ClassNode adalah ADT pohon dengan nama kelas, 
nilai-nilai mahasiswa, dan subkelas sebagai children-nya. 
4. Rekursi dan Relasi Rekursif: Fungsi find_max_score memanggil dirinya 
untuk setiap subclass. Relasi rekursifnya: T(n) = T(k1) + T(k2) + … + T(kn) + c 
(c adalah pencarian lokal) 
5. Penalaran Formal: 
o Basis: Jika node tidak ada (None), return -∞ (benar). 
o Induksi: Jika semua subclass mengembalikan nilai maksimum 
dengan benar, maka hasil parent adalah nilai maksimum dari 
seluruh struktur.

<!-- page 7 -->
23 
 
o Efisiensi waktu: O(n), di mana n = jumlah semua simpul (kelas + 
subkelas). 
Kesimpulan 
Program ini menggabungkan: 
 
Konsep matematika (fungsi max), 
 
Ekspresi dan evaluasi logika numerik, 
 
Rekursi sebagai teknik traversal, 
 
ADT (struktur tree), 
 
Penalaran formal melalui analisis rekursi dan kompleksitas. 
 
Kode Program Lengkap sebagai pembanding: 
 
# Struktur data abstrak menggunakan dictionary bersarang 
kelas = { 
    "Kelas A": { 
        "Alice": 85, 
        "Bob": 90, 
        "Charlie": 78 
    }, 
    "Kelas B": { 
        "Dina": 88, 
        "Eka": 92, 
        "Farhan": 80 
    }, 
    "Kelas C": { 
        "Gina": 79, 
        "Haris": 95, 
        "Indra": 84 
    } 
} 
 
# Fungsi rekursif untuk mencari nilai tertinggi 
def cari_nilai_tertinggi(data_kelas): 
    max_nama = None 
    max_nilai = -1 
 
    for kelas, daftar_mahasiswa in data_kelas.items():

<!-- page 8 -->
24 
 
        for nama, nilai in daftar_mahasiswa.items(): 
            if nilai > max_nilai: 
                max_nilai = nilai 
                max_nama = nama 
    return max_nama, max_nilai 
 
# Fungsi utama 
def main(): 
    nama_tertinggi, nilai_tertinggi = cari_nilai_tertinggi(kelas) 
    print(f"Mahasiswa dengan nilai tertinggi adalah {nama_tertinggi} dengan nilai 
{nilai_tertinggi}") 
 
# Menjalankan program 
if __name__ == "__main__": 
    main() 
 
 
 
Praktikum Mandiri: Perbandingan Efisiensi 
1. Efisiensi Linear Search dan Binary Search 
Prosedur penulisan Kode Program dan penjelasan: 
a. Persiapan modul program 
import time # Modul untuk mengukur waktu eksekusi import random # 
Modul untuk membuat data acak 
 
b. Membuat data produk: daftar acak sebanyak 100.000 ID produk 
data_produk = sorted(random.sample(range(1, 1000000), 100000)) 
 
c. Memilih satu ID produk secara acak dari dalam daftar untuk diuji 
pencariannya 
target = random.choice(data_produk) 
 
d. Implementasi Linear Search 
def linear_search(data, key): for item in data: if item == key: return True 
return False 
 
e. Implementasi Binary Search

<!-- page 9 -->
25 
 
def binary_search(data, key): left, right = 0, len(data) - 1 while left <= 
right: mid = (left + right) // 2 if data[mid] == key: return True elif data[mid] 
< key: left = mid + 1 else: right = mid - 1 return False 
 
f. Mengukur waktu eksekusi Linear Search 
start = time.time() linear_search(data_produk, target) end = time.time() 
print(f"Linear Search: {end - start:.6f} detik") 
 
g. Mengukur waktu eksekusi Binary Search 
start = time.time() binary_search(data_produk, target) end = time.time() 
print(f"Binary Search: {end - start:.6f} detik") 
Kode Python: 
 
import time 
import random 
 
# Membuat data produk: daftar acak sebanyak 100.000 ID produk 
data_produk = sorted(random.sample(range(1, 1000000), 100000)) 
 
# Memilih satu ID produk secara acak dari dalam daftar untuk diuji 
pencariannya 
target = random.choice(data_produk) 
 
# Implementasi Linear Search 
def linear_search(data, key): 
    for item in data: 
        if item == key: 
            return True 
    return False 
 
# Implementasi Binary Search 
def binary_search(data, key): 
    left, right = 0, len(data) - 1 
    while left <= right: 
        mid = (left + right) // 2 
        if data[mid] == key: 
            return True 
        elif data[mid] < key: 
            left = mid + 1 
        else: 
            right = mid - 1

<!-- page 10 -->
26 
 
    return False 
 
# Mengukur waktu eksekusi Linear Search 
start = time.time() 
linear_search(data_produk, target) 
end = time.time() 
print(f"Linear Search: {end - start:.6f} detik") 
 
# Mengukur waktu eksekusi Binary Search 
start = time.time() 
binary_search(data_produk, target) 
end = time.time() 
print(f"Binary Search: {end - start:.6f} detik") 
 
 
Penjelasan per Baris: 
Baris 1–2: import time – Mengimpor modul time untuk mencatat waktu mulai dan 
selesai proses pencarian. import random – Mengimpor modul random untuk 
membuat data dan memilih target pencarian secara acak. 
Baris 4: data_produk = sorted(random.sample(range(1, 1000000), 100000)) – 
Membuat 100.000 ID produk acak dari rentang 1 sampai 1.000.000, lalu 
mengurutkannya. – Diperlukan pengurutan agar binary search dapat bekerja. 
Baris 6: target = random.choice(data_produk) – Memilih satu nilai dari 
data_produk secara acak sebagai target pencarian. 
Baris 9–13: def linear_search(data, key): … – Fungsi linear_search menelusuri 
seluruh data satu per satu. – Jika menemukan key, fungsi mengembalikan True. – 
Jika tidak ditemukan setelah akhir list, mengembalikan False. 
Baris 16–25: def binary_search(data, key): … – Fungsi binary_search menggunakan 
prinsip divide-and-conquer. – Menentukan batas kiri dan kanan, lalu 
membandingkan nilai tengah. – Jika key lebih kecil dari nilai tengah, pencarian ke 
kiri; jika lebih besar, ke kanan. – Mengulangi proses hingga ditemukan atau batas 
habis. 
Baris 28–30: start = time.time() – Mencatat waktu mulai linear search. 
linear_search(data_produk, target) – Menjalankan pencarian linear. end = 
time.time() – Mencatat waktu selesai. print(…) – Menampilkan selisih waktu 
eksekusi.

<!-- page 11 -->
27 
 
Baris 33–35: Sama seperti di atas, tetapi untuk pencarian menggunakan binary 
search. 
Output Contoh: 
Linear Search: 0.025000 detik 
Binary Search: 0.000002 detik 
(hasil bisa berbeda setiap dijalankan karena data dan target dipilih acak) 
Kesimpulan: 
 
Linear Search memiliki kompleksitas O(n) → waktu bertambah seiring 
ukuran data. 
 
Binary Search memiliki kompleksitas O(log n) → jauh lebih efisien untuk 
data besar. 
 
Perbandingan Grafis: 
Berikut adalah versi lengkap kode Python yang membandingkan performa Linear 
Search dan Binary Search dengan: 
 
Pengujian sebanyak 10 iterasi untuk masing-masing algoritma 
 
Penghitungan waktu rata-rata 
 
Visualisasi hasil dalam bentuk grafik batang menggunakan matplotlib 
 
import time 
import random 
import matplotlib.pyplot as plt 
 
# Fungsi Linear Search 
def linear_search(data, key): 
    for item in data: 
        if item == key: 
            return True 
    return False 
 
# Fungsi Binary Search 
def binary_search(data, key): 
    left, right = 0, len(data) - 1 
    while left <= right: 
        mid = (left + right) // 2

<!-- page 12 -->
28 
 
        if data[mid] == key: 
            return True 
        elif data[mid] < key: 
            left = mid + 1 
        else: 
            right = mid - 1 
    return False 
 
# Fungsi untuk mengukur rata-rata waktu eksekusi 
def rata_rata_waktu(algoritma, data, iterasi=10): 
    total_waktu = 0 
    for _ in range(iterasi): 
        target = random.choice(data) 
        start = time.time() 
        algoritma(data, target) 
        end = time.time() 
        total_waktu += (end - start) 
    return total_waktu / iterasi 
 
# Persiapan data 
data_produk = sorted(random.sample(range(1, 1000000), 100000)) 
 
# Jumlah iterasi pengujian 
N_ITERASI = 10 
 
# Hitung rata-rata waktu eksekusi 
rata_linear = rata_rata_waktu(linear_search, data_produk, N_ITERASI) 
rata_binary = rata_rata_waktu(binary_search, data_produk, N_ITERASI) 
 
# Tampilkan hasil dalam teks 
print(f"Rata-rata waktu Linear Search: {rata_linear:.6f} detik") 
print(f"Rata-rata waktu Binary Search: {rata_binary:.6f} detik") 
 
# Visualisasi dalam bentuk grafik 
algoritma = ['Linear Search', 'Binary Search'] 
waktu = [rata_linear, rata_binary] 
 
plt.figure(figsize=(8, 5)) 
plt.bar(algoritma, waktu, color=['skyblue', 'salmon']) 
plt.title('Perbandingan Rata-rata Waktu Eksekusi (10 iterasi)') 
plt.ylabel('Waktu (detik)') 
plt.grid(axis='y', linestyle='--', alpha=0.7) 
plt.tight_layout()

<!-- page 13 -->
29
 
Catatan:
 

 
Visualisasi graf k akan muncul secara otomat s (jika dijalankan di Jupyter
Notebook, Google Colab, atau editor dengan dukungan graf k sepert VS
Code + Jupyter).
