---
source: moodle-prac.labsi.web.id/course-82/langkah-langkah-praktikum-6-assignment-LANGKAH_20LANGKAH_20PRAKTIKUM_206.pdf
type: modul
course_id: 82
title: langkah-langkah-praktikum-6-assignment-LANGKAH_20LANGKAH_20PRAKTIKUM_206
pages: 3
---

# langkah-langkah-praktikum-6-assignment-LANGKAH_20LANGKAH_20PRAKTIKUM_206

<!-- page 1 -->
MODUL PRAKTIKUM 6: RESTFUL API MODERN 
DENGAN FASTAPI: SKEMA DATA, VALIDASI, DAN 
ENDPOINTS 
1. Deskripsi 
Modul ini membekali mahasiswa dengan kemampuan membangun antarmuka 
pemrograman aplikasi web modern (RESTful API) menggunakan kerangka kerja 
asinkron FastAPI. Mahasiswa akan belajar merancang resource endpoints, 
menerapkan semantik kata kerja HTTP (GET, POST, PUT, DELETE), melakukan 
validasi payload otomatis berbasis skema deklaratif Pydantic v2, serta menguji 
interaktivitas API melalui dokumentasi OpenAPI / Swagger UI.  
 
 
• 
Perangkat Lunak / Tools: Python 3.11+, FastAPI, Uvicorn, Browser 
(Swagger UI).  
 
• 
Aturan Penggunaan AI: Praktikan diwajibkan memahami skema validasi 
Pydantic 
yang 
dihasilkan. 
Dilarang 
mengabaikan 
pesan 
error 
422 
Unprocessable Entity saat payload request tidak sesuai skema.  
 
2. Syarat Kompetensi 
• 
Memahami konsep dasar protokol HTTP (Status Code, Methods, Headers, 
JSON).  
 
• 
Memahami modularitas fungsi dan dictionary Python.  
 
3. Standar Kompetensi 
• 
Mampu merancang endpoint API yang mematuhi standar kata kerja dan 
status kode HTTP RESTful.  
 
• 
Mampu membuat model skema Pydantic untuk serialisasi keluaran dan 
validasi ketat masukan payload.  
 
• 
Mampu mengoperasikan server ASGI Uvicorn dan menguji integrasi endpoint 
menggunakan Swagger UI.  
 
4. Dasar Teori 
REST (Representational State Transfer) adalah gaya arsitektur komunikasi data 
client-server berbasis protokol stateless HTTP.  
 
 
• 
FastAPI: Kerangka kerja berkinerja tinggi yang dibangun di atas Starlette dan 
Pydantic.  
 
• 
Pydantic Schemas (DTO): Memvalidasi tipe data masukan secara otomatis 
saat runtime dan menyaring data keluaran agar data sensitif tidak bocor ke 
publik.  
 
• 
HTTP Semantics:

<!-- page 2 -->
o GET: Membaca resource (200 OK).  
 
o POST: Membuat resource baru (201 Created).  
 
o PUT: Memperbarui resource secara utuh (200 OK).  
 
o DELETE: Menghapus data (204 No Content atau 200 OK).  
 
o 422 Unprocessable Entity: Dihasilkan otomatis saat skema validasi 
masukan tidak terpenuhi.  
 
LANGKAH – LANGKAH PRAKTIKUM 
 
Langkah 1: Instalasi Paket 
Bash 
pip install fastapi "uvicorn[standard]" pydantic 
Langkah 2: Membangun Modul REST API Berbasis Skema 
Buat berkas api_akademik.py: 
 
Python 
# api_akademik.py 
from fastapi import FastAPI, HTTPException, status 
from pydantic import BaseModel, Field 
from typing import List, Optional 
import uuid 
 
app = FastAPI( 
    title="Portal Akademik API", 
    description="Implementasi standar REST API menggunakan FastAPI & Pydantic", 
    version="1.0.0" 
) 
 
# Simulasi Database In-Memory 
DATABASE_MAHASISWA = {} 
 
# 1. Definisi Skema Pydantic 
class MahasiswaCreate(BaseModel): 
    nim: str = Field(..., min_length=9, max_length=12, pattern="^[0-9]+$", description="NIM wajib 
angka") 
    nama: str = Field(..., min_length=3, max_length=100) 
    prodi: str = Field(default="Sistem Informasi") 
    ipk: float = Field(..., ge=0.0, le=4.0, description="IPK dalam skala 4.0") 
 
class MahasiswaResponse(BaseModel): 
    id: str 
    nim: str 
    nama: str 
    prodi: str 
    ipk: float 
    status_aktif: bool 
 
# 2. Endpoints Operasi REST

<!-- page 3 -->
@app.post("/mahasiswa", response_model=MahasiswaResponse, 
status_code=status.HTTP_201_CREATED) 
def buat_mahasiswa(payload: MahasiswaCreate): 
    # Cek duplikasi NIM 
    for mhs in DATABASE_MAHASISWA.values(): 
        if mhs["nim"] == payload.nim: 
            raise HTTPException( 
                status_code=status.HTTP_409_CONFLICT, 
                detail=f"Mahasiswa dengan NIM {payload.nim} sudah terdaftar!" 
            ) 
             
    mhs_id = str(uuid.uuid4()) 
    record = payload.model_dump() 
    record["id"] = mhs_id 
    record["status_aktif"] = True 
    DATABASE_MAHASISWA[mhs_id] = record 
    return record 
 
@app.get("/mahasiswa", response_model=List[MahasiswaResponse], 
status_code=status.HTTP_200_OK) 
def ambil_semua_mahasiswa(): 
    return list(DATABASE_MAHASISWA.values()) 
 
@app.get("/mahasiswa/{mhs_id}", response_model=MahasiswaResponse, 
status_code=status.HTTP_200_OK) 
def ambil_mahasiswa_by_id(mhs_id: str): 
    if mhs_id not in DATABASE_MAHASISWA: 
        raise HTTPException( 
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"Mahasiswa dengan ID '{mhs_id}' tidak ditemukan!" 
        ) 
    return DATABASE_MAHASISWA[mhs_id] 
 
@app.delete("/mahasiswa/{mhs_id}", status_code=status.HTTP_200_OK) 
def hapus_mahasiswa(mhs_id: str): 
    if mhs_id not in DATABASE_MAHASISWA: 
        raise HTTPException( 
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"Mahasiswa dengan ID '{mhs_id}' tidak ditemukan!" 
        ) 
    del DATABASE_MAHASISWA[mhs_id] 
    return {"status": "success", "message": f"Data mahasiswa {mhs_id} berhasil dihapus."} 
Langkah 3: Menjalankan Server dan Uji Antarmuka Swagger 
Jalankan server ASGI: 
 
 
Bash 
uvicorn api_akademik:app --reload --port 8000 
Buka peramban ke: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs). Ujilah 
pengiriman data valid dan data invalid (misal: isi IPK dengan 5.5) dan amati respon 
validasi otomatis.
