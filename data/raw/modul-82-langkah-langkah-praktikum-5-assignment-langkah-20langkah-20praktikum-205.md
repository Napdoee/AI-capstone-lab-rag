---
source: moodle-prac.labsi.web.id/course-82/langkah-langkah-praktikum-5-assignment-LANGKAH_20LANGKAH_20PRAKTIKUM_205.pdf
type: modul
course_id: 82
title: langkah-langkah-praktikum-5-assignment-LANGKAH_20LANGKAH_20PRAKTIKUM_205
pages: 4
---

# langkah-langkah-praktikum-5-assignment-LANGKAH_20LANGKAH_20PRAKTIKUM_205

<!-- page 1 -->
MODUL PRAKTIKUM 5: ARSITEKTUR BERLAPIS 
(LAYERED ARCHITECTURE) 
1. Deskripsi 
Modul ini mentransformasi pemahaman mahasiswa mengenai rancang bangun 
perangkat lunak berskala menengah dengan menerapkan pola arsitektur berlapis 
(Layered Architecture / N-Tier). Mahasiswa akan memisahkan kode sistem ke dalam 
direktori independen: Presentation Layer (antarmuka), Business Logic Layer (aturan 
proses data), dan Data Access Layer (interaksi penyimpanan data).  
 
 
• 
Perangkat Lunak / Tools: Python 3.11+, VS Code, Terminal.  
 
• 
Aturan Penggunaan AI: Praktikan dilarang menyatukan logika validasi bisnis 
ke dalam file presentasi/UI. Setiap lapisan wajib mematuhi pemisahan 
tanggung jawab (separation of concerns).  
 
2. Syarat Kompetensi 
• 
Menguasai konsep dasar manipulasi dictionary, list, dan fungsi modul di 
Python.  
 
• 
Memahami prinsip dasar modularitas dan exception handling.  
 
3. Standar Kompetensi 
• 
Mampu menstrukturkan berkas kode ke dalam lapisan antarmuka, logika 
bisnis, dan akses data.  
 
• 
Mampu mengisolasi aturan bisnis (business rules) murni dari dependensi 
eksternal penyimpanan.  
 
• 
Mampu mengimplementasikan penanganan galat berjenjang menggunakan 
custom domain exceptions.  
 
4. Dasar Teori 
• 
Layered Architecture: Pola desain yang membagi sistem menjadi lapisan-
lapisan hierarkis dengan tanggung jawab spesifik:  
 
 
1. Presentation Layer: Mengatur interaksi langsung dengan user (input 
keyboard, tampilan menu, output format). Lapisan ini hanya bertugas 
meneruskan masukan pengguna ke Business Logic Layer.  
 
2. Business Logic Layer (Service): Mengatur alur logika inti, aturan 
validasi harga/stok, perhitungan, dan verifikasi kriteria bisnis sebelum 
data diteruskan ke tempat penyimpanan.  
 
3. Data Access Layer (Repository): Bertanggung jawab melakukan 
operasi CRUD (Create, Read, Update, Delete) ke media data fisik.

<!-- page 2 -->
4. Database / Storage: Media penyimpanan fisik data (simulasi list/dict 
atau database riil).  
 
5. LANGKAH-LANGKAH PRAKTIKUM 
 
Susun struktur folder proyek berikut: 
 
Langkah 1: Membuat Lapisan Penyimpanan Data Fisik 
Buat berkas database.py: 
ython 
# database.py 
# Simulasi penyimpanan data fisik di memori 
products = [] 
Langkah 2: Membuat Lapisan Akses Data (Data Access Layer) 
Buat berkas data_access.py: 
hon 
# data_access.py 
from database import products 
 
def tambah_produk(produk: dict) -> None: 
    products.append(produk) 
 
def ambil_semua_produk() -> list: 
    return products 
 
def hapus_produk(nama: str) -> bool: 
    global products 
    awal = len(products) 
    products[:] = [p for p in products if p["nama"].lower() != nama.lower()] 
    return len(products) < awal 
 
Langkah 3: Membuat Lapisan Logika Bisnis (Business Logic Layer) 
Buat berkas business_logic.py: 
 
 
Python 
# business_logic.py 
import data_access 
 
class BusinessValidationError(Exception): 
    pass 
 
def buat_produk(nama: str, harga: float) -> dict: 
    # Penegakan aturan bisnis 
    if not nama or not nama.strip(): 
        raise BusinessValidationError("Nama produk tidak boleh kosong!") 
    if harga <= 0: 
        raise BusinessValidationError("Harga produk wajib lebih besar dari 0!") 
 
    produk_baru = {"nama": nama.strip(), "harga": harga} 
    data_access.tambah_produk(produk_baru) 
    return produk_baru 
 
def ambil_produk() -> list:

<!-- page 3 -->
return data_access.ambil_semua_produk() 
 
def hapus_produk(nama: str) -> None: 
    if not nama or not nama.strip(): 
        raise BusinessValidationError("Nama produk yang ingin dihapus wajib diisi!") 
    berhasil = data_access.hapus_produk(nama.strip()) 
    if not berhasil: 
        raise BusinessValidationError(f"Produk dengan nama '{nama}' tidak ditemukan!") 
 
Langkah 4: Membuat Lapisan Presentasi Antarmuka (Presentation Layer) 
Buat berkas interface_terminal.py: 
 
 
Python 
# interface_terminal.py 
import business_logic 
 
def tampilkan_menu(): 
    print("\n=== SISTEM PRODUK (LAYERED ARCHITECTURE) ===") 
    print("1. Tambah Produk") 
    print("2. Lihat Semua Produk") 
    print("3. Hapus Produk") 
    print("4. Keluar") 
 
def jalankan_aplikasi(): 
    while True: 
        tampilkan_menu() 
        pilihan = input("Pilih menu (1-4): ") 
 
        if pilihan == "1": 
            nama = input("Masukkan nama produk: ") 
            try: 
                harga = float(input("Masukkan harga produk: ")) 
                business_logic.buat_produk(nama, harga) 
                print("-> Sukses: Produk berhasil ditambahkan.") 
            except ValueError: 
                print("-> Galat Input: Format harga wajib berupa angka!") 
            except business_logic.BusinessValidationError as e: 
                print(f"-> Aturan Bisnis Dilanggar: {e}") 
 
        elif pilihan == "2": 
            daftar = business_logic.ambil_produk() 
            if not daftar: 
                print("-> Informasi: Belum ada data produk.") 
            else: 
                print("\n--- DAFTAR PRODUK ---") 
                for idx, p in enumerate(daftar, 1): 
                    print(f"{idx}. {p['nama']} - Rp{p['harga']:,.0f}") 
 
        elif pilihan == "3": 
            nama = input("Masukkan nama produk yang akan dihapus: ") 
            try: 
                business_logic.hapus_produk(nama) 
                print(f"-> Sukses: Produk '{nama}' berhasil dihapus.") 
            except business_logic.BusinessValidationError as e: 
                print(f"-> Gagal Menghapus: {e}")

<!-- page 4 -->
elif pilihan == "4": 
            print("Terima kasih telah menggunakan sistem.") 
            break 
        else: 
            print("-> Pilihan menu tidak valid!") 
 
Langkah 5: Membuat File Titik Masuk Utama (Main Entrypoint) 
Buat berkas main.py: 
 
 
Python 
# main.py 
import interface_terminal 
 
if __name__ == "__main__": 
    interface_terminal.jalankan_aplikasi()
