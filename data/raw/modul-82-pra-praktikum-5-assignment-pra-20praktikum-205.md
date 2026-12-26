---
source: moodle-prac.labsi.web.id/course-82/pra-praktikum-5-assignment-PRA_20PRAKTIKUM_205.pdf
type: modul
course_id: 82
title: pra-praktikum-5-assignment-PRA_20PRAKTIKUM_205
pages: 1
---

# pra-praktikum-5-assignment-PRA_20PRAKTIKUM_205

<!-- page 1 -->
PRA PRAKTIKUM 
 
Perluas arsitektur berlapis di atas dengan menambahkan gerbang Autentikasi Login 
Bertingkat sebelum menu produk terbuka: 
 
 
1. Di database.py: Tambahkan struktur data users = {"admin": "rahasia123"}.  
 
2. Di data_access.py: Tambahkan fungsi cek_user(username).  
 
3. Di business_logic.py: Buat fungsi proses_login(username, password) yang 
memverifikasi: 
 
o Username dan password tidak boleh kosong.  
 
o Jika percobaan gagal lebih dari 3 kali, lemparkan eksepsi 
AccountBlockedError.  
 
4. Di interface_terminal.py: Buat dialog terminal login yang menangani respon 
salah password atau akun terblokir.
