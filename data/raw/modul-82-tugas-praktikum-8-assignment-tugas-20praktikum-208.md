---
source: moodle-prac.labsi.web.id/course-82/tugas-praktikum-8-assignment-TUGAS_20PRAKTIKUM_208.pdf
type: modul
course_id: 82
title: tugas-praktikum-8-assignment-TUGAS_20PRAKTIKUM_208
pages: 1
---

# tugas-praktikum-8-assignment-TUGAS_20PRAKTIKUM_208

<!-- page 1 -->
TUGAS PRAKTIKUM: AI RESILIENCE & OBSERVABILITY 
• 
Waktu: 50 Menit  
 
• 
Kasus: Menangani simulator API eksternal yang melempar RateLimitError 
pada percobaan 1 dan 2, dan baru berhasil pada percobaan ke-3.  
 
• 
Instruksi: 
 
 
1. Terapkan mekanisme retry eksponensial (maksimal 3 kali retry).  
 
2. Pasang fallback service: jika panggilan tetap gagal setelah batas retry 
terlampaui, kembalikan hasil fallback lokal secara aman tanpa crash.  
 
3. Catat seluruh percobaan retry dan aktivasi fallback ke dalam berkas 
log terstruktur berformat JSON.
