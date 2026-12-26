---
source: moodle-prac.labsi.web.id/course-82/langkah-langkah-praktikum-3-assignment-LANGKAH-LANGKAH_203.pdf
type: modul
course_id: 82
title: langkah-langkah-praktikum-3-assignment-LANGKAH-LANGKAH_203
pages: 3
---

# langkah-langkah-praktikum-3-assignment-LANGKAH-LANGKAH_203

<!-- page 1 -->
MODUL PRAKTIKUM 3: PRINSIP SOLID BAGIAN 2 
(ISP, DIP, DAN DEPENDENCY INJECTION) 
 
1. Deskripsi 
Melanjutkan modul sebelumnya, praktikum ini berfokus pada dua pilar terakhir prinsip 
SOLID: Interface Segregation Principle (ISP) dan Dependency Inversion Principle 
(DIP), serta pola implementasinya melalui Dependency Injection (DI). Praktikan akan 
merekayasa ulang interface yang gemuk (fat interface) menjadi antarmuka ramping 
yang fokus pada kebutuhan klien, serta membalikkan ketergantungan modul tingkat 
tinggi agar tidak bergantung pada detail kelas tingkat rendah.  
 
• 
Perangkat Lunak / Tools: Python 3.11+, VS Code, Terminal.  
 
• 
Aturan Penggunaan AI: Penggunaan AI dibatasi untuk pemahaman 
konseptual. Dilarang menggunakan framework dependency injection otomatis 
(seperti Injector atau Pinject); modul ini mewajibkan pemahaman Manual 
Constructor Injection.  
 
2. Syarat Kompetensi 
• 
Memahami modul Interface (Modul 1) dan prinsip SOLID bagian 1 (Modul 2).  
 
3. Standar Kompetensi 
• 
Mampu mendeteksi interface yang melanggar ISP dan memecahnya menjadi 
beberapa antarmuka spesifik (role interfaces).  
 
• 
Mampu menerapkan DIP sehingga logika bisnis tingkat tinggi hanya 
bergantung pada lapisan abstraksi.  
 
• 
Mampu menerapkan pola Constructor Dependency Injection untuk memasok 
ketergantungan objek dari luar.  
 
4. Dasar Teori 
• 
Interface Segregation Principle (ISP): Klien tidak boleh dipaksa untuk 
bergantung pada antarmuka (interface) yang tidak digunakannya. Membuat 
antarmuka raksasa dengan banyak metode abstrak akan memaksa kelas 
turunan menuliskan metode kosong (dummy) atau melempar pengecualian 
yang tidak relevan. Lebih baik membuat banyak antarmuka kecil yang spesifik.  
 
• 
Dependency Inversion Principle (DIP): 
 
1. Modul tingkat tinggi (High-level modules) tidak boleh bergantung pada 
modul tingkat rendah (Low-level modules). Keduanya harus bergantung 
pada abstraksi.  
2. Abstraksi tidak boleh bergantung pada detail implementasi; sebaliknya 
detail implementasi harus bergantung pada abstraksi.  
 
• 
Dependency Injection (DI): Teknik di mana suatu objek menerima objek lain 
yang 
dibutuhkannya 
(dependensinya), 
biasanya 
disuntikkan 
melalui

<!-- page 2 -->
konstruktor (__init__). Hal ini menggantikan kebiasaan buruk membuat 
instance 
ketergantungan 
langsung 
di 
dalam 
kelas 
(self.service 
= 
ConcreteService()).  
 
5. Praktik Tertuntun (Dikerjakan dan dipelajari sebelum sesi Lab) 
 
Kasus 1: Mengatasi Pelanggaran ISP 
Perhatikan antarmuka perpustakaan terpadu yang buruk berikut: 
Python 
# bad_isp.py (KODE BURUK) 
class IPerpustakaanLengkap(ABC): 
    @abstractmethod 
    def pinjam_buku(self, id_buku: str): pass 
    @abstractmethod 
    def kembalikan_buku(self, id_buku: str): pass 
    @abstractmethod 
    def cetak_laporan_denda(self): pass  # Hanya relevan untuk staf/pustakawan 
Kelas AnggotaMahasiswa akan dipaksa mengimplementasikan 
cetak_laporan_denda(), padahal anggota tidak memiliki hak akses tersebut.  
 
Penyelesaian ISP: 
 
Python 
# clean_isp.py 
from abc import ABC, abstractmethod 
 
class IOperasiPeminjaman(ABC): 
    @abstractmethod 
    def pinjam_buku(self, id_buku: str) -> None: 
        pass 
 
    @abstractmethod 
    def kembalikan_buku(self, id_buku: str) -> None: 
        pass 
 
class ILaporanAdministrasi(ABC): 
    @abstractmethod 
    def cetak_laporan_denda(self) -> None: 
        pass 
 
# Anggota hanya mengimplementasikan interface peminjaman 
class AnggotaMahasiswa(IOperasiPeminjaman): 
    def pinjam_buku(self, id_buku: str) -> None: 
        print(f"Mahasiswa meminjam buku: {id_buku}") 
 
    def kembalikan_buku(self, id_buku: str) -> None: 
        print(f"Mahasiswa mengembalikan buku: {id_buku}") 
 
# Pustakawan mengimplementasikan kedua interface 
class Pustakawan(IOperasiPeminjaman, ILaporanAdministrasi): 
    def pinjam_buku(self, id_buku: str) -> None: 
        print(f"Pustakawan mencatat peminjaman buku: {id_buku}") 
 
    def kembalikan_buku(self, id_buku: str) -> None: 
        print(f"Pustakawan memproses pengembalian buku: {id_buku}")

<!-- page 3 -->
def cetak_laporan_denda(self) -> None: 
        print("Mencetak rekapitulasi denda bulanan perpustakaan.") 
Kasus 2: Menerapkan DIP dan Constructor Dependency Injection 
Buat berkas payment_system.py: 
 
 
Python 
# payment_system.py 
from abc import ABC, abstractmethod 
 
# 1. Lapisan Abstraksi (DIP: Kontrak yang disepakati) 
class IPaymentGateway(ABC): 
    @abstractmethod 
    def process_payment(self, amount: float) -> bool: 
        pass 
 
# 2. Modul Tingkat Rendah (Low-level concrete implementations) 
class MidtransGateway(IPaymentGateway): 
    def process_payment(self, amount: float) -> bool: 
        print(f"[Midtrans] Memproses tagihan transaksi sebesar Rp{amount:,.0f} via Virtual 
Account.") 
        return True 
 
class XenditGateway(IPaymentGateway): 
    def process_payment(self, amount: float) -> bool: 
        print(f"[Xendit] Memproses pembayaran tagihan sebesar Rp{amount:,.0f} via QRIS.") 
        return True 
 
# 3. Modul Tingkat Tinggi (High-level business module) 
class CheckoutService: 
    # Dependency Inversion: Bergantung pada IPaymentGateway, bukan MidtransGateway 
konkret 
    # Dependency Injection: Dependensi disuntikkan lewat constructor __init__ 
    def __init__(self, payment_gateway: IPaymentGateway): 
        self._gateway = payment_gateway 
 
    def complete_order(self, order_id: str, amount: float): 
        print(f"\n[CheckoutService] Memulai proses order {order_id}...") 
        if amount <= 0: 
            raise ValueError("Nominal pembayaran tidak valid!") 
         
        success = self._gateway.process_payment(amount) 
        if success: 
            print(f"[CheckoutService] Order {order_id} berhasil diselesaikan.") 
 
# 4. Program Eksekusi 
if __name__ == "__main__": 
    # Skenario 1: Menggunakan Midtrans 
    midtrans = MidtransGateway() 
    order1 = CheckoutService(payment_gateway=midtrans) 
    order1.complete_order("ORD-101", 350000) 
 
    # Skenario 2: Mengganti ke Xendit TANPA mengubah satu baris pun kode CheckoutService 
    xendit = XenditGateway() 
    order2 = CheckoutService(payment_gateway=xendit) 
    order2.complete_order("ORD-102", 500000)
