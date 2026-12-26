---
source: moodle-prac.labsi.web.id/course-82/tugas-praktikum-6-assignment-TUGAS_20PRAKTIKUM_206.pdf
type: modul
course_id: 82
title: tugas-praktikum-6-assignment-TUGAS_20PRAKTIKUM_206
pages: 1
---

# tugas-praktikum-6-assignment-TUGAS_20PRAKTIKUM_206

<!-- page 1 -->
TUGAS PRAKTIKUM 
• 
Waktu: 50 Menit  
• 
Kasus: Membangun REST API registrasi laboratorium. 
• 
Instruksi: 
1. Buat endpoint POST /lab-registrations dengan skema request Pydantic: 
▪ 
nim: string tepat 10 karakter angka.  
▪ 
ruang_lab: string pilihan antara "LAB_A", "LAB_B", "LAB_C".  
▪ 
jam_ke: integer dalam rentang 1 hingga 8.  
2. Jika request valid, kembalikan status HTTP 201 Created beserta token unik 
UUID.  
3. Buat endpoint GET /lab-registrations dengan status HTTP 200 OK.  
4. Tunjukkan dokumentasi Swagger UI dan uji coba pengiriman data invalid 
(misal: isi jam_ke: 12) hingga muncul status 422 Unprocessable Entity.
