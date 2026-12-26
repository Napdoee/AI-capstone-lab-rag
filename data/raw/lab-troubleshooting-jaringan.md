---
source: lab-troubleshooting-jaringan
type: troubleshooting
title: Panduan Troubleshooting Jaringan Laboratorium Komputer
---

# Panduan Troubleshooting Jaringan Laboratorium Komputer

## Komputer Tidak Bisa Terhubung ke Jaringan (Kabel LAN)

Gejala: ikon jaringan menampilkan tanda silang atau status "No Internet".

Langkah:
1. Periksa kabel LAN terpasang kuat pada port RJ45 komputer dan port switch.
2. Periksa lampu indikator pada port LAN komputer menyala atau berkedip.
3. Buka Command Prompt, jalankan perintah ipconfig. Periksa alamat IPv4.
4. Jika alamat IPv4 diawali 169.254.x.x, komputer tidak mendapat IP dari DHCP. Jalankan ipconfig /release lalu ipconfig /renew.
5. Jalankan ping ke gateway, misalnya ping 192.168.1.1. Jika gagal, ganti kabel LAN atau pindah port switch.
6. Jika ping ke gateway berhasil tetapi internet tidak jalan, jalankan ping 8.8.8.8. Jika gagal, laporkan ke asisten karena masalah ada pada router.

## WiFi Laboratorium Tidak Muncul di Daftar Jaringan

Langkah:
1. Pastikan adaptor WiFi aktif pada laptop.
2. Matikan lalu nyalakan ulang WiFi (mode pesawat aktif lalu nonaktif).
3. Periksa apakah SSID lab terdaftar di daftar jaringan yang tersedia.
4. Jika SSID tidak muncul di beberapa perangkat sekaligus, laporkan ke asisten karena access point kemungkinan mati.
5. Jika SSID muncul tetapi tidak bisa terhubung, lupakan jaringan lalu sambungkan ulang dengan password yang benar.

## Konflik IP Address

Gejala: muncul peringatan "Windows has detected an IP address conflict" atau koneksi terputus bergantian.

Langkah:
1. Buka Command Prompt, jalankan ipconfig /release lalu ipconfig /renew.
2. Jika masih konflik, laporkan ke asisten untuk memeriksa daftar DHCP pada router.
3. Jangan mengatur IP statis secara manual tanpa instruksi asisten.

## Internet Lambat atau Terputus-putus

Langkah:
1. Jalankan ping 8.8.8.8 -t selama 30 detik, perhatikan apakah muncul "Request timed out".
2. Tutup aplikasi yang memakai bandwidth besar seperti streaming atau update game.
3. Periksa kabel LAN longgar atau tidak.
4. Jika lambat terjadi pada semua komputer, laporkan ke asisten karena kemungkinan masalah pada router atau penyedia layanan.

## Tidak Bisa Mengakses Server Lokal atau Aplikasi Praktikum

Langkah:
1. Pastikan komputer terhubung ke jaringan lab, bukan hotspot pribadi.
2. Periksa alamat server yang dituju sudah benar.
3. Jalankan ping ke alamat server. Jika berhasil, masalah pada layanan; jika gagal, masalah pada jaringan.
4. Periksa pengaturan firewall Windows tidak memblokir koneksi.
5. Laporkan ke asisten dengan menyertakan hasil ping dan alamat yang diakses.

## Router MikroTik Tidak Merespons

Gejala: perangkat tidak bisa membuka halaman konfigurasi router atau semua komputer kehilangan koneksi.

Langkah:
1. Periksa lampu indikator router: lampu power harus menyala, lampu port sesuai kabel yang dipakai harus berkedip.
2. Pastikan kabel power router terpasang dan tidak ada tombol reset yang tertekan.
3. Jangan menekan tombol reset router tanpa instruksi asisten, karena konfigurasi dapat hilang.
4. Laporkan ke asisten laboratorium jika router tidak merespons lebih dari 5 menit.

## Perintah Dasar yang Perlu Diingat

1. ipconfig untuk melihat alamat IP, gateway, dan DNS.
2. ipconfig /release dan ipconfig /renew untuk meminta ulang alamat IP dari DHCP.
3. ping 8.8.8.8 untuk menguji koneksi internet.
4. ping 192.168.1.1 untuk menguji koneksi ke gateway.
5. tracert 8.8.8.8 untuk melihat jalur koneksi jika internet lambat.
