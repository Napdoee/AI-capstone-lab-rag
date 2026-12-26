---
source: moodle-prac.labsi.web.id/course-82/tugas-praktikum-1-assignment-TUGAS_20PRAKTIKUM_20MODUL_201.pdf
type: modul
course_id: 82
title: tugas-praktikum-1-assignment-TUGAS_20PRAKTIKUM_20MODUL_201
pages: 1
---

# tugas-praktikum-1-assignment-TUGAS_20PRAKTIKUM_20MODUL_201

<!-- page 1 -->
TUGAS PRAKTIKUM 
• 
Waktu: 50 Menit  
• 
Kasus: Laboratorium membutuhkan modul pelacakan log aktivitas server 
kampus. 
• 
Instruksi: 
1. Buat tipe data inmutabel LogEntry menggunakan namedtuple dengan 
field: ip_address, endpoint, status_code (integer).  
2. Definisikan antarmuka ILogTracker berbasis abc.ABC dengan method 
abstrak record_log(entry: LogEntry) dan get_frequency_by_status().  
3. Buat kelas MemoryLogTracker yang mematuhi antarmuka tersebut: 
▪ 
Menggunakan Counter untuk menghitung frekuensi kemunculan 
setiap status code (200, 404, 500).  
▪ 
Menggunakan defaultdict(list) untuk memetakan daftar endpoint 
yang diakses per status code.  
▪ 
Menggunakan set untuk mendata daftar unik alamat IP yang 
pernah melakukan request.
