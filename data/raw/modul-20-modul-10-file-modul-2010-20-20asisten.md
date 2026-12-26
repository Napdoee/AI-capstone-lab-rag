---
source: moodle-prac.labsi.web.id/course-20/modul-10-file-Modul_2010_20-_20Asisten.pdf
type: modul
course_id: 20
title: modul-10-file-Modul_2010_20-_20Asisten
pages: 4
---

# modul-10-file-Modul_2010_20-_20Asisten

<!-- page 1 -->
MODUL PRAKTIKUM 10 
1. Deskripsi Studi Kasus: "Battle Arena - Mahasiswa vs 
Asisten" 
Latar Belakang 
Dalam studi kasus ini, praktikan diminta untuk mengembangkan sebuah simulasi permainan 
Turn-Based RPG sederhana berbasis Java GUI (Swing). Permainan ini mensimulasikan 
"pertarungan" akademis antara karakter Mahasiswa (Hero) melawan Asisten Laboratorium 
(Boss Enemy) bernama "Asisten Struda". 
Tujuan utama dari pengembangan aplikasi ini adalah menerapkan konsep Polimorfisme, 
Kelas Abstrak, dan Antarmuka (Interface) dalam konteks aplikasi visual yang interaktif. 
Skenario Permainan 
1. Pemilihan Karakter: Pengguna dapat memilih satu dari tiga tipe karakter: Warrior (Kelas 
A), Mage (Kelas B), atau Paladin (Kelas C). 
2. Mekanisme Bertarung: * Setiap karakter memiliki Health Point (HP) dan Damage dasar. 
○ Hanya karakter tertentu yang memiliki kemampuan sihir (Magic). 
3. Lawan (Boss - "The Unbeatable"): Lawan adalah "Asisten Struda". 
○ PENTING: Asisten Struda didesain memiliki statistik yang jauh di atas mahasiswa. 
Hal ini untuk mensimulasikan realita bahwa melawan revisi asisten itu sangat sulit. 
Hampir mustahil bagi mahasiswa untuk menang*.* 
4. Kondisi Menang/Kalah: 
○ Menang: Jika HP Asisten mencapai 0 (Sangat Kecil Kemungkinan). 
○ Kalah: Jika HP Karakter Mahasiswa mencapai 0 (Sangat Besar Kemungkinan). 
2. Syarat Kompetensi (Learning Outcomes) 
Setelah menyelesaikan tugas ini, praktikan diharapkan mampu: 
1. Menerapkan Abstract Class sebagai kerangka dasar objek. 
2. Menerapkan Interface untuk memberikan kemampuan (behavior) tambahan pada objek 
tertentu. 
3. Membuat antarmuka pengguna (GUI) yang proper, modern, dan responsif menggunakan 
Java Swing. 
4. Menangani Event Handling (Button Action) dan logika permainan sederhana. 
3. Arsitektur Kelas & Keseimbangan Game (Game

<!-- page 2 -->
Balancing) 
Praktikan WAJIB mengikuti spesifikasi statistik (HP & Damage) di bawah ini untuk memastikan 
tingkat kesulitan sesuai skenario. 
A. Kelas Abstrak: GameCharacter 
Kelas ini berfungsi sebagai blueprint untuk semua entitas yang ada di dalam game. 
● Atribut: 
○ name (String) 
○ hp (int) 
○ maxHp (int) 
○ damage (int) 
B. Antarmuka: CastSpell 
Antarmuka ini hanya diimplementasikan oleh karakter yang memiliki kemampuan sihir. 
● Metode Kontrak: castMagicString(), getManaCost(), getMagicDamage(). 
C. Kelas Turunan (Concrete Classes) & Spesifikasi Stats 
1. Warrior (Kelas A): 
○ HP: 150. 
○ Damage Fisik: 10 - 15. 
○ Tidak memiliki sihir. 
2. Mage (Kelas B): 
○ HP: 100. 
○ Damage Fisik: 5. 
○ Magic Damage: 50- 80 (Damage terbesar mahasiswa, tapi boros mana). 
○ Pastikan mage punya mana 
○ Implements CastSpell. 
3. Paladin (Kelas C): 
○ HP: 130. 
○ Damage Fisik: 10. 
○ Magic Effect: Heal 20 HP (Hanya memperpanjang penderitaan sebelum kalah). 
○ Implements CastSpell. 
4. BossEnemy (Asisten Struda): 
○ HP: 1000 (Sangat Tebal). 
○ Damage Dasar: 40. 
○ Skill Khusus (Random 20% chance): "Revisi Total" -> Memberikan 100 Damage 
(Instan Kill untuk Mage).

<!-- page 3 -->
4. Requirement Antarmuka Pengguna (UI Design) 
Desain antarmuka harus terlihat modern (Proper UI) dengan ketentuan sebagai berikut: 
Tema Visual 
● Warna Dasar: Gelap (Dark Mode / Dark Grey) untuk mengurangi kelelahan mata dan 
meningkatkan estetika gaming. 
● Font: Gunakan font Sans-Serif (seperti Segoe UI atau Arial) agar terlihat bersih. 
Komponen Layout 
1. Header: Menampilkan Judul Game di bagian atas. 
2. Battle Area (Tengah): Menggunakan Split View (Kiri vs Kanan). 
○ Panel Kiri (Player): Menampilkan Avatar, Nama, ComboBox Pemilihan Hero, HP Bar, 
dan Mana Info. 
○ Panel Kanan (Enemy): Menampilkan Avatar, Nama "Asisten Struda", dan HP Bar 
Musuh. 
3. Log Area (Bawah - Tengah): Area teks (Scrollable) untuk menampilkan riwayat 
pertarungan. 
4. Action Panel (Bawah): Tombol aksi utama. 
Kustomisasi Komponen 
● Health Bar: Warna bar harus berubah dinamis. 
● Tombol Magic: Tombol ini harus Non-Aktif (Disabled) secara otomatis jika karakter 
yang dipilih tidak mengimplementasikan interface CastSpell. 
5. Logika Permainan (Game Logic) 
Alur permainan harus mengikuti logika Turn-Based berikut: 
1. Mulai: Game memuat data karakter dan mereset HP musuh. 
2. Giliran Player: 
○ Player menyerang -> Kurangi HP Musuh (sedikit). 
○ Cek kemenangan (sangat jarang terjadi). 
3. Giliran Musuh (Otomatis): 
○ Musuh membalas serangan. 
○ Logika Serangan Musuh: 
■ Pilih satu serangan secara acak dari daftar berikut: 
■ "Asisten melempar modul tebal!" (Damage 20) 
■ "Asisten melakukan REVISI TOTAL!" (Damage 100 - Critical) 
■ "Asisten menyuruh test Live Coding" (Damage 35) 
■ "Asisten bertanya: kenapa error codinganmu ?" (Damage 45 - Mental

<!-- page 4 -->
Damage) 
○ Cek kekalahan (Sering terjadi). 
6. Kriteria Penilaian 
Komponen 
Deskripsi 
Bobot 
Konsep OOP 
Penerapan pewarisan, 
abstrak, dan interface yang 
tepat. 
30% 
Fungsionalitas 
Game berjalan tanpa crash, 
HP berkurang dengan 
benar sesuai stats yang 
ditentukan. 
30% 
UI/UX 
Kerapian layout, pemilihan 
warna, dan interaktivitas 
komponen. 
25% 
Kreativitas 
Modifikasi fitur tambahan. 
15% 
"Selamat Mengerjakan. Ingat, Asisten Selalu Benar!"
