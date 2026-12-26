---
source: lab-troubleshooting-software
type: troubleshooting
title: Panduan Troubleshooting Software Praktikum
---

# Panduan Troubleshooting Software Praktikum

## Perintah python Tidak Dikenali di Command Prompt

Gejala: muncul pesan "python is not recognized as an internal or external command".

Langkah:
1. Periksa Python sudah terinstal melalui Control Panel atau menu Settings Aplikasi.
2. Saat instalasi, pastikan opsi "Add Python to PATH" dicentang.
3. Jika belum dicentang, instal ulang Python dan centang opsi tersebut.
4. Tutup dan buka kembali Command Prompt, lalu jalankan python --version.
5. Jika masih gagal, tambahkan folder instalasi Python dan folder Scripts ke variabel PATH.

## pip Tidak Bisa Menginstal Paket

Gejala: muncul pesan error saat menjalankan pip install.

Langkah:
1. Jalankan python -m pip install --upgrade pip untuk memperbarui pip.
2. Periksa koneksi internet komputer.
3. Jika error karena izin akses, jalankan Command Prompt sebagai administrator.
4. Jika paket tertentu gagal dikompilasi, gunakan versi paket yang lebih lama atau minta asisten menyarankan versi yang sesuai.
5. Jalankan pip install dengan nama paket yang benar, perhatikan ejaan.

## VS Code Tidak Menemukan Python Interpreter

Langkah:
1. Buka Command Palette dengan Ctrl + Shift + P, pilih "Python: Select Interpreter".
2. Pilih interpreter Python yang terinstal, misalnya Python 3.11 atau versi yang dipakai praktikum.
3. Pastikan ekstensi Python resmi dari Microsoft sudah terinstal.
4. Muat ulang jendela VS Code dengan "Developer: Reload Window".
5. Jika interpreter tidak muncul, periksa PATH Python.

## XAMPP Apache Tidak Bisa Start (Port 80 Terpakai)

Gejala: Apache pada XAMPP berhenti dengan pesan port 80 already in use.

Langkah:
1. Buka XAMPP Control Panel, klik tombol Config pada Apache, pilih httpd.conf.
2. Cari baris Listen 80 dan ganti menjadi Listen 8080.
3. Cari baris ServerName localhost:80 dan ganti menjadi localhost:8080.
4. Simpan file, lalu Start Apache kembali.
5. Akses aplikasi melalui http://localhost:8080.

## MySQL pada XAMPP Tidak Bisa Start

Langkah:
1. Periksa port 3306 tidak dipakai aplikasi lain.
2. Buka XAMPP Control Panel, klik Config pada MySQL, ubah port jika perlu.
3. Pastikan folder data MySQL tidak rusak; jika perlu minta asisten memeriksa log error di folder mysql/data.
4. Jalankan XAMPP sebagai administrator.

## Arduino IDE Tidak Mendeteksi Port Board

Langkah:
1. Periksa kabel USB Arduino terpasang dan berfungsi.
2. Pasang driver CH340 atau driver sesuai board Arduino Uno R3.
3. Pada Arduino IDE, pilih Tools, lalu Port, pilih port yang muncul (misalnya COM3 pada Windows).
4. Pilih Tools, lalu Board, pilih Arduino Uno.
5. Cabut dan pasang kembali kabel USB, lalu cek daftar port lagi.

## Akun Praktikum Terkunci atau Tidak Bisa Login

Langkah:
1. Pastikan username dan password sesuai yang diberikan asisten.
2. Periksa Caps Lock tidak aktif.
3. Jika terkunci, minta asisten mengatur ulang password melalui menu Akun pada aplikasi laboratorium.
4. Jika lupa nama kelas, tanyakan kepada asisten sebelum mencoba login berulang kali.

## Software Tidak Boleh Diinstal Sendiri

Mahasiswa tidak diperbolehkan menginstal software baru di PC laboratorium tanpa izin asisten. Ajukan kebutuhan software kepada asisten laboratorium agar dipasang secara resmi.
