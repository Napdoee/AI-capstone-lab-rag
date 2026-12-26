---
source: moodle-prac.labsi.web.id/course-82/langkah-langkah-praktikum-10-assignment-LANGKAH_20PRAKTIKUM_20PRAKTIKUM_2010.pdf
type: modul
course_id: 82
title: langkah-langkah-praktikum-10-assignment-LANGKAH_20PRAKTIKUM_20PRAKTIKUM_2010
pages: 3
---

# langkah-langkah-praktikum-10-assignment-LANGKAH_20PRAKTIKUM_20PRAKTIKUM_2010

<!-- page 1 -->
MODUL PRAKTIKUM 10: ANALISIS MODERN 
RENDERING (CSR VS SSR) DAN CAPSTONE 
ENGINEERING DEFENSE 
1. Deskripsi 
Sebagai modul penutup perkuliahan praktikum, mahasiswa mengevaluasi arsitektur 
penyajian antarmuka web modern: Client-Side Rendering (CSR) versus Server-Side 
Rendering (SSR). Mahasiswa akan mengukur metrik kritis performa web (Core Web 
Vitals) menggunakan peramban DevTools/Lighthouse, serta mempertahankan 
rancang bangun arsitektur sistem perangkat lunak yang telah dibangun sepanjang 
semester dalam sesi Oral Code Defense.  
 
 
• 
Perangkat Lunak / Tools: Python 3.11+, FastAPI, Google Chrome DevTools, 
Lighthouse.  
 
• 
Aturan Penggunaan AI: Praktikan dilarang memberikan klaim subjektif 
performa tanpa menyertakan bukti data kuantitatif audit lab.  
 
2. Syarat Kompetensi 
• 
Telah menyelesaikan Modul 1 hingga Modul 9.  
 
• 
Memahami siklus pemrosesan DOM pada peramban web.  
 
3. Standar Kompetensi 
• 
Mampu menganalisis komparasi trade-off antara arsitektur CSR dan SSR 
secara saintifik.  
 
• 
Mampu melakukan audit metrik Core Web Vitals (LCP, FCP, CLS).  
 
• 
Mampu mempertahankan keputusan arsitektur perangkat lunak dalam sesi 
Oral Code Defense.  
 
4. Dasar Teori 
• 
CSR (Client-Side Rendering): Server hanya mengirimkan berkas HTML 
minim dan JavaScript. Peramban client memproses eksekusi script dan 
mengambil data dari API. Keunggulan: beban server ringan; kelemahan: First 
Contentful Paint (FCP) lambat pada koneksi lemah.  
 
• 
SSR (Server-Side Rendering): Server merakit dokumen HTML secara utuh 
bersama data sebelum dikirimkan ke peramban client. Keunggulan: konten 
instan terlihat dan ramah terhadap mesin pencari (SEO); kelemahan: beban 
CPU server lebih tinggi.  
 
• 
Core Web Vitals: Metrik standar industri untuk mengukur pengalaman 
pengguna nyata, mencakup kecepatan pemuatan elemen visual utama 
(Largest Contentful Paint - LCP) dan kestabilan layout (Cumulative Layout 
Shift - CLS).

<!-- page 2 -->
5. LANGKAH LANGKAH PRAKTIKUM 
 
Buat berkas rendering_demo.py: 
 
 
Python 
# rendering_demo.py 
from fastapi import FastAPI 
from fastapi.responses import HTMLResponse 
import time 
 
app = FastAPI(title="CSR vs SSR Benchmark") 
 
DATA_KURIKULUM = [ 
    {"kode": "SIN101", "nama": "Algoritma Pemrograman", "sks": 3}, 
    {"kode": "SIN442", "nama": "Pemrograman Lanjut", "sks": 3}, 
    {"kode": "SIN503", "nama": "Arsitektur Enterprise", "sks": 3} 
] 
 
# 1. Endpoint Data REST untuk Halaman CSR 
@app.get("/api/kurikulum") 
def get_kurikulum_data(): 
    time.sleep(0.4) # Simulasi latensi database 
    return DATA_KURIKULUM 
 
# 2. Halaman Berbasis Client-Side Rendering (CSR) 
@app.get("/render-csr", response_class=HTMLResponse) 
def render_csr(): 
    return """ 
    <!DOCTYPE html> 
    <html> 
    <head><title>Katalog CSR</title></head> 
    <body> 
        <h1>Katalog Kurikulum (Arsitektur CSR)</h1> 
        <p id="loading">Sedang mengambil data dari API...</p> 
        <ul id="daftar-matkul"></ul> 
        <script> 
            fetch('/api/kurikulum') 
                .then(r => r.json()) 
                .then(items => { 
                    document.getElementById('loading').style.display = 'none'; 
                    const ul = document.getElementById('daftar-matkul'); 
                    items.forEach(itm => { 
                        const li = document.createElement('li'); 
                        li.innerText = `${itm.kode} - ${itm.nama} (${itm.sks} SKS)`; 
                        ul.appendChild(li); 
                    }); 
                }); 
        </script> 
    </body> 
    </html> 
    """ 
 
# 3. Halaman Berbasis Server-Side Rendering (SSR) 
@app.get("/render-ssr", response_class=HTMLResponse) 
def render_ssr():

<!-- page 3 -->
time.sleep(0.4) # Simulasi perakitan data di sisi server 
    baris_html = "".join([f"<li>{itm['kode']} - {itm['nama']} ({itm['sks']} SKS)</li>" for itm in 
DATA_KURIKULUM]) 
    return f""" 
    <!DOCTYPE html> 
    <html> 
    <head><title>Katalog SSR</title></head> 
    <body> 
        <h1>Katalog Kurikulum (Arsitektur SSR)</h1> 
        <ul id="daftar-matkul"> 
            {baris_html} 
        </ul> 
    </body> 
    </html> 
    """ 
Verifikasi Profiling DevTools: 
 
 
1. Jalankan uvicorn rendering_demo.py --port 8000. 
 
2. Buka Google Chrome DevTools pada tab Network, atur kecepatan ke Fast 
3G. 
 
3. Buka /render-csr dan amati grafik waterfall: catat jeda waktu antara HTML 
dimuat dan data teks muncul.  
 
4. Buka /render-ssr: perhatikan bahwa teks konten mata kuliah langsung tampil 
pada frame pertama dokumen HTML.
