---
source: moodle-prac.labsi.web.id/course-45/modul-2-file-Modul_202.pdf
type: modul
course_id: 45
title: modul-2-file-Modul_202
pages: 8
---

# modul-2-file-Modul_202

<!-- page 1 -->
8 
 
a.
Mahasiswa mampu menjelaskan mengapa dan bagaimana algoritma
menyelesaikan masalah komputasi.
b.
Mahasiswa mampu membuat algoritma untuk menyelesaikan masalah
komputasi.

<!-- page 2 -->
9 
c.
Mahasiswa 
mampu 
menjelaskan 
bagaimana 
program
mengimplementasikan algoritma dalam hal pemrosesan instruksi, eksekusi
program, dan proses yang berjalan.
Standar Kompetensi 
Setelah menyelesaikan praktikum ini, mahasiswa diharapkan mencapai 
kompetensi minimal berikut: 
1. Mahasiswa mampu memahami dan mengimplementasikan algoritma
pengurutan (sorting) untuk mengatur data secara terstruktur dan efisien.
2. Mahasiswa mampu memahami dan mengimplementasikan algoritma
pencarian (searching) untuk menemukan data secara cepat dan tepat
dalam suatu struktur data.
Dasar Teori 
1.
Algoritma Pengurutan (Sorting)
Pengurutan adalah proses menyusun data dalam urutan tertentu, seperti
menaik (ascending) atau menurun (descending). Pengurutan mempermudah 
pencarian, analisis, dan visualisasi data. 
Jenis algoritma pengurutan yang umum: 
1. Bubble Sort
2. Selection Sort
3. Insertion Sort
4. Merge Sort, dll.:
Contoh: Bubble Sort (Ascending): 
data = [5, 3, 8, 1, 4] 
n = len(data) 
for i in range(n): 
    for j in range(0, n-i-1): 
if data[j] > data[j+1]: 
    data[j], data[j+1] = data[j+1], data[j]  # tukar posisi 
print("Data setelah diurutkan:", data)

<!-- page 3 -->
10 
2.
Algoritma Pencarian (Searching)
Pencarian adalah proses menemukan data tertentu dalam kumpulan data.
Algoritma pencarian sangat penting untuk efisiensi akses data. 
Jenis algoritma pencarian: 
1. Linear Search (pencarian satu per satu)
2. Binary Search (pencarian menggunakan prinsip "bagi dua" – pada data yang
sudah terurut):
Contoh: Linear Search: 
data = [10, 25, 30, 45, 50] 
target = 30 
found = False 
for i in range(len(data)): 
    if data[i] == target: 
print(f"Data ditemukan di indeks ke-{i}") 
found = True 
break 
if not found: 
    print("Data tidak ditemukan") 
Contoh: Binary Search (Pencarian Biner): 
Binary Search hanya bisa digunakan pada data yang sudah terurut. Algoritma ini 
bekerja 
dengan 
membandingkan 
elemen 
tengah 
dengan 
target, 
lalu 
mempersempit ruang pencarian menjadi setengah setiap langkahnya. 
Contoh Program Binary Search (Ascending) 
def binary_search(data, target): 
    low = 0 
    high = len(data) - 1 
    while low <= high: 
mid = (low + high) // 2 
if data[mid] == target: 
    return mid 
elif data[mid] < target: 
    low = mid + 1 
else: 
    high = mid - 1

<!-- page 4 -->
11 
    return -1 
# Data harus terurut 
data = [10, 20, 30, 40, 50] 
target = 30 
hasil = binary_search(data, target) 
if hasil != -1: 
    print(f"Data ditemukan di indeks ke-{hasil}") 
else: 
    print("Data tidak ditemukan") 
Perbandingan Waktu Eksekusi Sederhana: 
Algoritma 
Kompleksitas Waktu 
(Worst Case
Keterangan Singkat 
Linear Search 
O(n)
Periksa satu per satu 
Binary Search 
O(log n) 
Lebih cepat, tapi data 
harus terurut 
Bubble Sort 
O(n²) 
Lambat untuk data 
besar 
Merge Sort 
O(n log n) 
Lebih efisien untuk data 
besar 
 
1. Pisah Array: Bagi array menjadi dua bagian hingga tersisa elemen tunggal
di setiap bagian.
2. Rekursi: Lakukan pemanggilan rekursif untuk membagi bagian lebih kecil
lagi.
3. Penggabungan: Setelah array terpecah menjadi bagian kecil, urutkan dan
gabungkan dua bagian menjadi satu array terurut.
4. Ulangi hingga selesai: Ulangi langkah 3 untuk semua bagian hingga seluruh
array terurut.

<!-- page 5 -->
12 
Pseudo Code Merge Sort (Python) 
Fungsi MergeSort(array): 
    Jika panjang array > 1: 
Bagi array menjadi dua bagian: 
    kiri ← array hingga tengah 
    kanan ← array dari tengah hingga akhir 
Panggil MergeSort(kiri) 
Panggil MergeSort(kanan) 
Inisialisasi tiga indeks: i ← 0, j ← 0, k ← 0 
Selama i < panjang kiri dan j < panjang kanan: 
    Jika kiri[i] < kanan[j]: 
   array[k] ← kiri[i] 
   i ← i + 1 
    Jika tidak: 
   array[k] ← kanan[j] 
   j ← j + 1 
    k ← k + 1 
Salin sisa elemen kiri (jika ada) 
Salin sisa elemen kanan (jika ada) 
    Kembalikan array yang sudah diurutkan 
Kode Python Merge Sort 
def merge_sort(array): 
    if len(array) > 1: 
# Langkah 1: Pisahkan array 
mid = len(array) // 2 
left_half = array[:mid] 
right_half = array[mid:] 
# Langkah 2: Rekursi 
merge_sort(left_half) 
merge_sort(right_half) 
# Langkah 3: Penggabungan 
i = j = k = 0 
# Bandingkan elemen kiri dan kanan, gabungkan 
while i < len(left_half) and j < len(right_half): 
    if left_half[i] < right_half[j]:

<!-- page 6 -->
13 
   array[k] = left_half[i] 
   i += 1 
    else: 
   array[k] = right_half[j] 
   j += 1 
    k += 1 
# Salin sisa elemen dari left_half jika ada 
while i < len(left_half): 
    array[k] = left_half[i] 
    i += 1 
    k += 1 
# Salin sisa elemen dari right_half jika ada 
while j < len(right_half): 
    array[k] = right_half[j] 
    j += 1 
    k += 1 
# Contoh penggunaan 
data = [38, 27, 43, 3, 9, 82, 10] 
merge_sort(data) 
print("Array setelah diurutkan:", data) 
Perbandingan Performa Algoritma 
Bubble Sort vs Merge Sort 
import time 
import random 
# Bubble Sort 
def bubble_sort(arr): 
    n = len(arr) 
    for i in range(n): 
for j in range(0, n - i - 1): 
    if arr[j] > arr[j + 1]: 
   arr[j], arr[j + 1] = arr[j + 1], arr[j] 
# Merge Sort 
def merge_sort(arr): 
    if len(arr) > 1: 
mid = len(arr) // 2 
left = arr[:mid] 
right = arr[mid:] 
merge_sort(left) 
merge_sort(right)

<!-- page 7 -->
14 
i = j = k = 0 
while i < len(left) and j < len(right): 
    if left[i] < right[j]: 
   arr[k] = left[i] 
   i += 1 
    else: 
   arr[k] = right[j] 
   j += 1 
    k += 1 
while i < len(left): 
    arr[k] = left[i] 
    i += 1 
    k += 1 
while j < len(right): 
    arr[k] = right[j] 
    j += 1 
    k += 1 
# Dataset acak 
data_size = 2000 
original_data = [random.randint(1, 10000) for _ in range(data_size)] 
# Uji Bubble Sort 
data_bubble = original_data.copy() 
start = time.time() 
bubble_sort(data_bubble) 
end = time.time() 
print(f"Bubble Sort waktu eksekusi: {end - start:.5f} detik") 
# Uji Merge Sort 
data_merge = original_data.copy() 
start = time.time() 
merge_sort(data_merge) 
end = time.time() 
print(f"Merge Sort waktu eksekusi: {end - start:.5f} detik") 
Pada eksperimen ini kalian akan mengamati dan membandingkan dua algoritma 
pengurutan: Bubble Sort dan Merge Sort. 
a. Bubble Sort adalah algoritma sederhana namun tidak efisien untuk dataset
besar. Algoritma ini bekerja dengan menukar elemen bersebelahan secara
berulang sampai seluruh elemen terurut. Kompleksitas waktunya: O(n²) —
sangat lambat jika data banyak.
b.
Merge Sort adalah algoritma pengurutan efisien yang menggunakan prinsip
"divide and conquer" (membagi dan menaklukkan). Ia membagi array
menjadi 
dua 
bagian, 
mengurutkan 
masing-masing 
bagian, 
lalu

<!-- page 8 -->
15 
menggabungkannya kembali secara terurut.Kompleksitas waktunya: O(n log 
n) — jauh lebih efisien untuk data besar.
 
# Linear Search 
def linear_search(arr, target): 
    for i in range(len(arr)): 
if arr[i] == target: 
    return i 
    return -1 
# Binary Search 
def binary_search(arr, target): 
    low, high = 0, len(arr) - 1 
    while low <= high: 
mid = (low + high) // 2 
if arr[mid] == target: 
    return mid 
elif arr[mid] < target: 
    low = mid + 1 
else: 
    high = mid - 1 
    return -1 
# Siapkan data terurut untuk binary search 
sorted_data = sorted(original_data) 
target = random.choice(sorted_data) 
# Uji Linear Search 
start = time.time() 
linear_search(sorted_data, target) 
end = time.time() 
print(f"Linear Search waktu eksekusi: {end - start:.7f} detik") 
# Uji Binary Search 
start = time.time() 
binary_search(sorted_data, target) 
end = time.time() 
print(f"Binary Search waktu eksekusi: {end - start:.7f} detik")
