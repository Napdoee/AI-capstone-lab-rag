---
source: moodle-prac.labsi.web.id/course-82/praktik-tertuntun-1-assignment-LANGKAH-LANGKAH_20MODUL_201.pdf
type: modul
course_id: 82
title: praktik-tertuntun-1-assignment-LANGKAH-LANGKAH_20MODUL_201
pages: 4
---

# praktik-tertuntun-1-assignment-LANGKAH-LANGKAH_20MODUL_201

<!-- page 1 -->
MODUL PRAKTIKUM 1: INTERFACE CONTRACTS 
DAN STRUKTUR DATA KOLEKSI (COLLECTIONS) 
1. Deskripsi 
Modul ini membekali mahasiswa dengan pemahaman mendalam mengenai 
perancangan antarmuka (Interface) menggunakan Abstract Base Classes (ABC) serta 
manipulasi struktur data koleksi standar pada Python. Mahasiswa akan menguasai 
penggunaan koleksi bawaan (tuple, list, dict, set) dan modul pembantu collections 
(namedtuple, defaultdict, Counter) untuk mengorganisasi data secara efisien tanpa 
pembengkakan kode (boilerplate).  
 
 
• 
Perangkat Lunak / Tools: Python 3.11+, Visual Studio Code, Terminal.  
 
• 
Aturan Penggunaan AI: Praktikan diperbolehkan menggunakan AI untuk 
mencari dokumentasi fungsi standar pustaka Python. Dilarang menyalin 
langsung kode pemecahan kasus praktikum mandiri tanpa pemahaman 
struktur logika data.  
 
2. Syarat Kompetensi 
• 
Mengetahui konsep dasar kelas dan pewarisan dasar (inheritance) di Python.  
 
• 
Memahami tipe data primitif dan struktur perulangan.  
 
3. Standar Kompetensi 
• 
Mampu membuat interface formal menggunakan modul 
abc untuk 
memaksakan implementasi metode kontrak pada kelas turunan.  
 
• 
Mampu memilih tipe koleksi data yang tepat (tuple, list, dict, set) sesuai 
karakteristik kebutuhan bisnis aplikasi.  
 
• 
Mampu mengimplementasikan namedtuple, defaultdict, dan Counter untuk 
menyederhanakan agregasi serta rekapitulasi data.  
 
4. Dasar Teori 
• 
Interface dengan ABC: Python tidak memiliki kata kunci interface seperti 
Java atau C#. Antarmuka didefinisikan menggunakan kelas dasar abc.ABC 
dengan 
penanda 
dekorator 
@abstractmethod. 
Kelas 
turunan 
wajib 
mengimplementasikan seluruh metode abstrak yang telah ditentukan sebelum 
dapat diinstansiasi menjadi objek.  
 
• 
Tipe Koleksi Bawaan (Built-in Collections):  
 
 
o tuple: Bersifat inmutabel (tidak dapat diubah setelah dibuat), cepat, dan 
cocok untuk data koordinat, rekod statis, atau pasangan kunci-nilai 
konstan.  
 
o list: Urutan berindeks yang dinamis dan mutabel.

<!-- page 2 -->
o set: Himpunan elemen unik tanpa urutan, dioptimalkan untuk operasi 
keanggotaan cepat dan eliminasi duplikasi data.  
 
o dict: Pasangan key-value asosiatif berkinerja tinggi.  
 
• 
Modul Collections: 
 
 
o namedtuple: Membuat subkelas tuple dengan nama field eksplisit, 
meningkatkan keterbacaan kode (self-documenting code) tanpa 
mengorbankan sifat immutability.  
 
o defaultdict: Varian kamus yang menyediakan nilai bawaan otomatis jika 
kunci yang diakses belum terdaftar, sehingga menghindari galat 
KeyError.  
 
o Counter: Subkelas dictionary yang dirancang khusus untuk memetakan 
dan menghitung frekuensi data terulang secara instan.  
 
5. Praktik Tertuntun (Dikerjakan dan dipelajari sebelum sesi Lab) 
 
Buat direktori praktikum_modul1/ dan buat berkas inventory_collections.py: 
 
Python 
# inventory_collections.py 
from abc import ABC, abstractmethod 
from collections import namedtuple, defaultdict, Counter 
 
# 1. Representasi Entitas Data menggunakan namedtuple 
Item = namedtuple("Item", ["sku", "nama", "kategori", "harga"]) 
 
# 2. Definisi Interface Kontrak 
class IInventoryManager(ABC): 
    @abstractmethod 
    def tambah_item(self, item: Item) -> None: 
        """Menambahkan entitas item ke media penyimpanan""" 
        pass 
 
    @abstractmethod 
    def ambil_semua_item(self) -> list: 
        """Mengembalikan daftar semua item""" 
        pass 
 
    @abstractmethod 
    def rekap_kategori(self) -> dict: 
        """Mengelompokkan item berdasarkan kategori""" 
        pass 
 
    @abstractmethod 
    def hitung_frekuensi_kategori(self) -> Counter: 
        """Menghitung jumlah kemunculan barang per kategori""" 
        pass 
 
# 3. Implementasi Konkret Pengelola Inventaris

<!-- page 3 -->
class MemoryInventoryManager(IInventoryManager): 
    def __init__(self): 
        # Penggunaan list bawaan untuk daftar item 
        self._daftar_item: list[Item] = [] 
        # Penggunaan set untuk pelacakan kode SKU unik (menghindari duplikasi) 
        self._sku_terdaftar: set[str] = set() 
        # Penggunaan defaultdict untuk pengelompokan kategori otomatis 
        self._indeks_kategori: defaultdict[str, list[Item]] = defaultdict(list) 
        # Penggunaan Counter untuk statistik 
        self._statistik_kategori: Counter = Counter() 
 
    def tambah_item(self, item: Item) -> None: 
        if item.sku in self._sku_terdaftar: 
            raise ValueError(f"SKU {item.sku} sudah terdaftar di sistem!") 
         
        self._daftar_item.append(item) 
        self._sku_terdaftar.add(item.sku) 
        self._indeks_kategori[item.kategori].append(item) 
        self._statistik_kategori[item.kategori] += 1 
 
    def ambil_semua_item(self) -> list[Item]: 
        return self._daftar_item 
 
    def rekap_kategori(self) -> dict[str, list[Item]]: 
        return dict(self._indeks_kategori) 
 
    def hitung_frekuensi_kategori(self) -> Counter: 
        return self._statistik_kategori 
 
# 4. Program Eksekusi 
if __name__ == "__main__": 
    manager = MemoryInventoryManager() 
 
    # Membuat rekod data menggunakan namedtuple 
    produk1 = Item(sku="SKU-001", nama="Laptop Dell", kategori="Elektronik", harga=12000000) 
    produk2 = Item(sku="SKU-002", nama="Mouse Wireless", kategori="Elektronik", 
harga=250000) 
    produk3 = Item(sku="SKU-003", nama="Buku Pemrograman", kategori="Pustaka", 
harga=150000) 
    produk4 = Item(sku="SKU-004", nama="Keyboard Mekanikal", kategori="Elektronik", 
harga=850000) 
 
    # Memasukkan data ke koleksi 
    for p in [produk1, produk2, produk3, produk4]: 
        manager.tambah_item(p) 
 
    print("=== DAFTAR SEMUA PRODUK (LIST & NAMEDTUPLE) ===") 
    for item in manager.ambil_semua_item(): 
        print(f"[{item.sku}] {item.nama} - Rp{item.harga:,} (Kategori: {item.kategori})") 
 
    print("\n=== PENGELOMPOKAN KATEGORI (DEFAULTDICT) ===") 
    for kat, items in manager.rekap_kategori().items(): 
        print(f"Kategori '{kat}':") 
        for itm in items: 
            print(f"  * {itm.nama}") 
 
    print("\n=== STATISTIK JUMLAH PER KATEGORI (COUNTER) ===")

<!-- page 4 -->
frekuensi = manager.hitung_frekuensi_kategori() 
    for kat, jml in frekuensi.items(): 
        print(f"Total item {kat}: {jml}" 
 
) 
Verifikasi Hasil Eksekusi: 
Jalankan python inventory_collections.py. Pastikan seluruh item tercatat, kategori 
terkelompokkan otomatis oleh defaultdict, dan jumlah frekuensi kemunculan terhitung 
akurat melalui objek Counter.
