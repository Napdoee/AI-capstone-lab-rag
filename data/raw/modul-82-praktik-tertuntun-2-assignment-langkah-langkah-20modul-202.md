---
source: moodle-prac.labsi.web.id/course-82/praktik-tertuntun-2-assignment-LANGKAH-LANGKAH_20MODUL_202.pdf
type: modul
course_id: 82
title: praktik-tertuntun-2-assignment-LANGKAH-LANGKAH_20MODUL_202
pages: 4
---

# praktik-tertuntun-2-assignment-LANGKAH-LANGKAH_20MODUL_202

<!-- page 1 -->
MODUL PRAKTIKUM 2: PRINSIP SOLID BAGIAN 1 
(SRP, OCP, DAN LSP) 
 
1. Deskripsi 
Modul ini mengkaji penerapan tiga pilar awal prinsip desain berorientasi objek SOLID: 
Single Responsibility Principle (SRP), Open/Closed Principle (OCP), dan Liskov 
Substitution Principle (LSP). Praktikan diajak membedah kode monolitik yang memiliki 
kopling tinggi, memisahkan alasan perubahan, serta menjamin bahwa kelas turunan 
dapat menggantikan kelas induk tanpa merusak integritas sistem.  
 
 
• 
Perangkat Lunak / Tools: Python 3.11+, VS Code, Terminal.  
 
• 
Aturan Penggunaan AI: Praktikan dilarang menyalin langsung hasil 
refaktorisasi AI tanpa mampu menjelaskan alasan pemisahan kelas pada sesi 
evaluasi lab.  
 
2. Syarat Kompetensi 
• 
Menguasai konsep dasar Interface menggunakan modul abc (Modul 1).  
 
• 
Memahami polimorfisme metode turunan (method overriding).  
 
3. Standar Kompetensi 
• 
Mampu mengidentifikasi pelanggaran SRP pada kelas besar (God Class) dan 
memecahnya ke dalam modul bertanggung jawab tunggal.  
 
• 
Mampu menerapkan prinsip OCP melalui abstraksi antarmuka sehingga fitur 
baru dapat ditambahkan tanpa memodifikasi kode inti yang sudah berjalan.  
 
• 
Mampu 
mendesain 
relasi 
kelas 
yang 
mematuhi 
LSP, 
mencegah 
pembentukan subclass yang merusak kontrak perilaku superclass.  
 
4. Dasar Teori 
• 
Single Responsibility Principle (SRP): Sebuah kelas hanya boleh memiliki 
satu alasan untuk berubah (one reason to change). Jika kelas menangani data, 
format pencetakan tampilan, dan penyimpanan ke berkas sekaligus, kelas 
tersebut rentan rusak saat ada perubahan kebutuhan pada salah satu fungsi 
tersebut.  
 
• 
Open/Closed Principle (OCP): Entitas perangkat lunak harus terbuka untuk 
perluasan (open for extension), namun tertutup untuk perubahan (closed for 
modification). Penambahan logika baru diwujudkan dengan menambahkan 
kelas baru turunan abstraksi, bukan dengan memodifikasi percabangan if-else 
pada kelas yang sudah ada.  
 
• 
Liskov Substitution Principle (LSP): Objek dari kelas turunan harus dapat 
menggantikan objek dari superclass tanpa menyebabkan perilaku tak terduga 
(unexpected behavior) atau melanggar invariant sistem. Subclass tidak boleh

<!-- page 2 -->
mempersempit aturan input atau melempar pengecualian pada metode yang 
didukung oleh superclass.  
 
5. LANGKAH LANGKAH PRAKTIKUM 
 
Kasus Awal: Kode Buruk Melanggar SRP, OCP, dan LSP 
Python 
# bad_billing.py (KODE BURUK - UNTUK DIANALISIS) 
class InvoiceService: 
    def __init__(self, customer: str, total_amount: float): 
        self.customer = customer 
        self.total_amount = total_amount 
 
    # Pelanggaran OCP: Perhitungan diskon terikat kuat pada hardcoded string 
    def calculate_discount(self, customer_type: str): 
        if customer_type == "REGULAR": 
            return self.total_amount * 0.05 
        elif customer_type == "VIP": 
            return self.total_amount * 0.20 
        return 0 
 
    # Pelanggaran SRP: Format cetak teks digabung ke domain billing 
    def print_to_console(self): 
        print(f"Faktur: {self.customer} | Total: {self.total_amount}") 
 
    # Pelanggaran SRP: Akses I/O file digabung ke kelas ini 
    def save_to_file(self, filename: str): 
        with open(filename, "w") as f: 
            f.write(f"{self.customer},{self.total_amount}") 
Langkah Refaktorisasi: Menerapkan SRP, OCP, dan LSP 
Buat direktori solid1_refactor/ dan susun berkas berikut: 
 
Buat berkas discounts.py (Kepatuhan OCP dan LSP): 
 
 
Python 
# discounts.py 
from abc import ABC, abstractmethod 
 
class IDiscountStrategy(ABC): 
    @abstractmethod 
    def calculate(self, total_amount: float) -> float: 
        """Menghitung nominal potongan harga berdasarkan total transaksi""" 
        pass 
 
class RegularCustomerDiscount(IDiscountStrategy): 
    def calculate(self, total_amount: float) -> float: 
        return total_amount * 0.05 
 
class VIPCustomerDiscount(IDiscountStrategy): 
    def calculate(self, total_amount: float) -> float: 
        return total_amount * 0.20 
 
class NoDiscount(IDiscountStrategy): 
    def calculate(self, total_amount: float) -> float:

<!-- page 3 -->
return 0.0 
Buat berkas invoice.py (Kepatuhan SRP): 
 
 
Python 
# invoice.py 
from discounts import IDiscountStrategy 
 
class Invoice: 
    def __init__(self, invoice_id: str, customer_name: str, total_amount: float, discount_strategy: 
IDiscountStrategy): 
        if total_amount < 0: 
            raise ValueError("Total transaksi tidak boleh bernilai negatif.") 
        self.invoice_id = invoice_id 
        self.customer_name = customer_name 
        self.total_amount = total_amount 
        self.discount_strategy = discount_strategy 
 
    def get_final_amount(self) -> float: 
        discount = self.discount_strategy.calculate(self.total_amount) 
        return self.total_amount - discount 
Buat modul terpisah untuk Presentasi dan Persistensi (SRP): 
 
 
Python 
# invoice_printers.py 
from invoice import Invoice 
 
class InvoiceConsolePrinter: 
    def print_receipt(self, invoice: Invoice) -> None: 
        print("----------------------------------------") 
        print(f"FAKTUR TRANSAKSI : {invoice.invoice_id}") 
        print(f"Pelanggan        : {invoice.customer_name}") 
        print(f"Total Awal       : Rp{invoice.total_amount:,.0f}") 
        print(f"Total Akhir      : Rp{invoice.get_final_amount():,.0f}") 
        print("----------------------------------------") 
 
# invoice_storage.py 
from invoice import Invoice 
 
class InvoiceFileRepository: 
    def save(self, invoice: Invoice, file_path: str) -> None: 
        with open(file_path, "a") as f: 
            f.write(f"{invoice.invoice_id}|{invoice.customer_name}|{invoice.get_final_amount()}\n") 
        print(f"[Storage] Faktur {invoice.invoice_id} berhasil disimpan ke {file_path}") 
Jalankan pengujian pada main.py: 
 
 
Python 
# main.py 
from discounts import RegularCustomerDiscount, VIPCustomerDiscount 
from invoice import Invoice 
from invoice_printers import InvoiceConsolePrinter 
from invoice_storage import InvoiceFileRepository 
 
if __name__ == "__main__":

<!-- page 4 -->
printer = InvoiceConsolePrinter() 
    storage = InvoiceFileRepository() 
 
    # Transaksi 1: Pelanggan Regular 
    inv1 = Invoice("INV-001", "Ahmad", 1000000, RegularCustomerDiscount()) 
    printer.print_receipt(inv1) 
    storage.save(inv1, "transaksi.txt") 
 
    # Transaksi 2: Pelanggan VIP (Menggunakan strategi diskon baru tanpa modifikasi kelas 
Invoice) 
    inv2 = Invoice("INV-002", "Nurul", 2000000, VIPCustomerDiscount()) 
    printer.print_receipt(inv2) 
    storage.save(inv2, "transaksi.txt")
