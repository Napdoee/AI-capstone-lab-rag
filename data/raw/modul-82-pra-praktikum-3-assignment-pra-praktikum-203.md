---
source: moodle-prac.labsi.web.id/course-82/pra-praktikum-3-assignment-PRA-PRAKTIKUM_203.pdf
type: modul
course_id: 82
title: pra-praktikum-3-assignment-PRA-PRAKTIKUM_203
pages: 1
---

# pra-praktikum-3-assignment-PRA-PRAKTIKUM_203

<!-- page 1 -->
PRA-PRAKTIKUM 3 
 
Sebuah sistem informasi rumah sakit memiliki rancangan awal di mana kelas 
DokterService langsung menginstansiasi objek SmsGateway di dalam konstruktornya 
(self.sms = SmsGateway()):  
 
 
1. Identifikasi pelanggaran prinsip DIP pada konstruksi tersebut.  
 
2. Lakukan refaktorisasi: Buat interface IMessageSender dengan metode 
kirim_pesan(penerima, isi).  
 
3. Buat dua implementasi konkret: EmailSender dan WhatsAppSender. 
 
4. Rancang ulang kelas DokterService agar menerima dependensi melalui 
constructor injection sehingga kanal notifikasi dokter dapat diganti sewaktu-
waktu secara dinamis.
