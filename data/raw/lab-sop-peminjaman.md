---
source: lab-sop-peminjaman
type: sop
title: SOP Peminjaman dan Pengembalian Alat Laboratorium Komputer
---

# SOP Peminjaman dan Pengembalian Alat Laboratorium Komputer

## Tujuan dan Ruang Lingkup

SOP ini mengatur prosedur peminjaman dan pengembalian alat Laboratorium Komputer Program Studi Sistem Informasi. Berlaku untuk seluruh mahasiswa yang menggunakan alat lab untuk kegiatan praktikum, penelitian, tugas akhir, atau kegiatan lain yang disetujui asisten laboratorium.

## Daftar Alat yang Dapat Dipinjam

Alat yang tersedia di laboratorium antara lain Laptop ASUS VivoBook 14, PC Desktop Lab, Proyektor Epson EB-X06, Router MikroTik RB750, Arduino Uno R3, dan Osiloskop Digital. Jumlah dan ketersediaan setiap alat dapat dilihat pada aplikasi peminjaman laboratorium.

## Syarat Peminjam

1. Peminjam adalah mahasiswa aktif Program Studi Sistem Informasi.
2. Peminjam mengisi data: NIM (tepat 10 digit angka), nama lengkap, ruang lab, tanggal pemakaian, jam ke berapa, alat yang dipinjam, jumlah, dan keperluan.
3. NIM yang tidak 10 digit atau nama kurang dari 3 karakter akan ditolak sistem.
4. Ruang lab yang dapat dipilih hanya LAB_A, LAB_B, atau LAB_C.
5. Jam pemakaian yang dapat dipilih adalah jam ke-1 sampai jam ke-8.
6. Tanggal pemakaian tidak boleh tanggal yang sudah lewat.

## Alur Peminjaman

1. Peminjam membuka menu Peminjaman pada aplikasi laboratorium.
2. Peminjam mengisi formulir peminjaman lengkap dengan data yang diminta.
3. Sistem memeriksa ketersediaan stok alat. Jika jumlah yang diminta melebihi stok tersedia, permintaan ditolak dengan pesan "Stok alat tidak mencukupi".
4. Jika data valid dan stok cukup, sistem membuat permintaan dengan status "menunggu" dan memberikan token unik berupa 32 karakter heksadesimal.
5. Asisten laboratorium memeriksa permintaan dan menetapkan status "disetujui" atau "ditolak".
6. Setelah status disetujui, peminjam mengambil alat di ruang lab dan menunjukkan token peminjaman kepada asisten.
7. Asisten menyerahkan alat dan mencatat kondisi alat saat diserahkan.

## Ketentuan Jumlah dan Prioritas

1. Jumlah alat yang dipinjam tidak boleh melebihi stok tersedia.
2. Praktikum yang sudah terjadwal di jadwal praktikum memiliki prioritas atas penggunaan alat.
3. Peminjaman untuk penelitian atau tugas akhir dapat dilakukan sepanjang tidak berbenturan dengan jadwal praktikum.
4. Satu peminjam dianjurkan meminjam alat sesuai kebutuhan agar alat dapat digunakan mahasiswa lain.

## Pengembalian Alat

1. Alat dikembalikan pada hari yang sama sesuai tanggal peminjaman, paling lambat akhir jam praktikum.
2. Asisten memeriksa kondisi alat saat dikembalikan.
3. Jika alat rusak atau tidak lengkap, peminjam mengisi laporan kerusakan.
4. Setelah alat diterima dengan baik, status peminjaman diubah menjadi "dikembalikan" dan stok alat bertambah kembali.
5. Peminjam wajib memastikan status peminjaman pada aplikasi sudah berubah menjadi "dikembalikan".

## Keterlambatan dan Sanksi

1. Pengembalian setelah batas waktu tanpa pemberitahuan dicatat sebagai keterlambatan.
2. Peminjam yang terlambat mengembalikan alat akan mendapat teguran lisan dari asisten laboratorium.
3. Keterlambatan berulang dapat menyebabkan peminjaman berikutnya ditolak.
4. Alat yang hilang atau rusak berat wajib diganti sesuai ketentuan yang berlaku di laboratorium.

## Pembatalan dan Penolakan

1. Permintaan berstatus "menunggu" dapat dibatalkan oleh peminjam sebelum disetujui asisten.
2. Permintaan ditolak jika stok tidak cukup, jadwal bentrok dengan praktikum terjadwal, atau data peminjam tidak lengkap.
3. Peminjam dapat mengajukan ulang permintaan setelah penyebab penolakan diperbaiki.

## Kontak dan Eskalasi

Jika aplikasi mengalami gangguan atau status peminjaman tidak berubah setelah disetujui, hubungi asisten laboratorium di ruang laboratorium komputer pada jam kerja atau laporkan melalui kanal pengaduan laboratorium.
