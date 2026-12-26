---
source: moodle-prac.labsi.web.id/course-82/pra-praktikum-2-assignment-PRA-PRAKTIKUM_20MODUL_202.pdf
type: modul
course_id: 82
title: pra-praktikum-2-assignment-PRA-PRAKTIKUM_20MODUL_202
pages: 1
---

# pra-praktikum-2-assignment-PRA-PRAKTIKUM_20MODUL_202

<!-- page 1 -->
PRA-PRAKTIKUM 
 
Perhatikan kasus pelanggaran LSP klasik pada sistem perbankan: Sebuah kelas 
induk AkunBank memiliki metode setor(nominal) dan tarik(nominal). Pengembang 
membuat turunan AkunDeposito yang jika dipanggil metode tarik(nominal) melempar 
galat Exception("Deposito tidak dapat ditarik sebelum jatuh tempo!").  
 
 
1. Jelaskan mengapa desain tersebut melanggar Liskov Substitution Principle 
(LSP).  
 
2. Refaktorisasi struktur kelas perbankan tersebut dengan membuat hierarki 
yang tepat (misal: memisahkan antarmuka rekening yang dapat ditarik 
sewaktu-waktu dan rekening berjangka) sehingga kode pemanggil (client) 
dapat memperlakukan setiap kelas turunan secara konsisten tanpa memeriksa 
tipe objek menggunakan isinstance().
