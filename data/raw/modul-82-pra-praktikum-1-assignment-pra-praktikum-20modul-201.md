---
source: moodle-prac.labsi.web.id/course-82/pra-praktikum-1-assignment-PRA-PRAKTIKUM_20MODUL_201.pdf
type: modul
course_id: 82
title: pra-praktikum-1-assignment-PRA-PRAKTIKUM_20MODUL_201
pages: 1
---

# pra-praktikum-1-assignment-PRA-PRAKTIKUM_20MODUL_201

<!-- page 1 -->
Pra-Praktikum Modul 1 
 
Sebuah sistem akademik membutuhkan pencatatan presensi mahasiswa: 
 
1. Buat tipe data inmutabel PresensiRecord menggunakan namedtuple dengan 
field: nim, kode_mk, status ("HADIR", "IZIN", "ALPA").  
 
2. Definisikan antarmuka IPresensiTracker dengan metode 
catat_kehadiran(record), ambil_rekap_status(), dan ambil_daftar_mahasiswa().  
 
3. Buat kelas PresensiTracker yang mematuhi antarmuka tersebut: 
 
 
o Gunakan set untuk mengumpulkan seluruh daftar NIM unik yang 
pernah melakukan presensi.  
 
o Gunakan Counter untuk menghitung total akumulasi kehadiran 
("HADIR", "IZIN", "ALPA").  
 
o Gunakan defaultdict(list) untuk mengelompokkan catatan presensi 
berdasarkan kode_mk.
