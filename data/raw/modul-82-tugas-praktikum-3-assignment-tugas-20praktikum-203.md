---
source: moodle-prac.labsi.web.id/course-82/tugas-praktikum-3-assignment-TUGAS_20PRAKTIKUM_203.pdf
type: modul
course_id: 82
title: tugas-praktikum-3-assignment-TUGAS_20PRAKTIKUM_203
pages: 1
---

# tugas-praktikum-3-assignment-TUGAS_20PRAKTIKUM_203

<!-- page 1 -->
TUGAS PRAKTIKUM 3: SOLID PART 2 (ISP & DEPENDENCY INJECTION) 
• 
Waktu: 50 Menit  
• 
Kasus: Diberikan satu interface gemuk IStudentPortal yang memiliki method: 
view_grades(), enroll_course(), input_grade(), dan publish_announcement().  
• 
Instruksi: 
1. Pecah interface tersebut mematuhi ISP menjadi dua role interface: 
IStudentAction (hanya view_grades dan enroll_course) dan 
ILecturerAction (hanya input_grade dan publish_announcement).  
2. Buat interface INotificationChannel dengan method send(message).  
3. Buat kelas KrsService yang menerima INotificationChannel melalui 
Constructor Dependency Injection (DIP).  
4. Tunjukkan pergantian implementasi notifikasi dari EmailNotification ke 
SMSNotification tanpa mengubah kode KrsService.
