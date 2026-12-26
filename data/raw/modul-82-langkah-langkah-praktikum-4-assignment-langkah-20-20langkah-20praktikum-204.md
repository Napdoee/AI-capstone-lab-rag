---
source: moodle-prac.labsi.web.id/course-82/langkah-langkah-praktikum-4-assignment-LANGKAH_20-_20LANGKAH_20PRAKTIKUM_204.pdf
type: modul
course_id: 82
title: langkah-langkah-praktikum-4-assignment-LANGKAH_20-_20LANGKAH_20PRAKTIKUM_204
pages: 3
---

# langkah-langkah-praktikum-4-assignment-LANGKAH_20-_20LANGKAH_20PRAKTIKUM_204

<!-- page 1 -->
MODUL PRAKTIKUM 4: VERSION CONTROL (GIT), 
ENVIRONMENT REPRODUCIBILITY, DAN CONFIG 
MANAGEMENT 
1. Deskripsi 
Modul ini membimbing mahasiswa mengelola siklus hidup kode sumber secara 
kolaboratif menggunakan Git standar industri, mencakup pengelolaan percabangan 
fitur (feature branches), penggabungan non-fast-forward (--no-ff), penandaan versi rilis 
(semantic versioning), isolasi runtime virtual environment, serta proteksi kredensial 
sensitif (secrets management) berbasis file .env.  
 
 
• 
Perangkat Lunak / Tools: Git CLI, Python 3.11+, VS Code, Terminal / Git 
Bash.  
 
• 
Aturan Penggunaan AI: Praktikan dilarang mengunggah berkas .env atau 
token kredensial ke repository publik, baik sengaja maupun melalui prompt AI.  
 
2. Syarat Kompetensi 
• 
Mengetahui struktur berkas dan operasi perintah terminal (CLI dasar: cd, ls, 
mkdir).  
 
• 
Memiliki akun personal di GitHub.  
 
3. Standar Kompetensi 
• 
Mampu mengelola alur kerja branching Git dan menyelesaikan konflik 
penggabungan (merge conflict).  
 
• 
Mampu menyusun berkas isolasi dependensi yang terkunci secara presisi 
demi menjamin keterulangan eksekusi lingkungan (reproducibility).  
 
• 
Mampu menerapkan manajemen konfigurasi aplikasi menggunakan variabel 
lingkungan secara aman.  
 
4. Dasar Teori 
Aplikasi modern menuntut pengelolaan artefak yang dapat direproduksi (reproducible 
build). Masalah "it works on my machine" umumnya berakar dari disparitas versi paket 
dependensi atau konfigurasi kredensial yang tidak terstandarisasi.  
 
• 
Git Branching Workflow: Cabang main dilindungi dan selalu stabil. 
Pengembangan fitur dilakukan pada cabang terpisah (feat/*) sebelum 
digabungkan kembali.  
 
• 
Semantic 
Versioning 
(SemVer): 
Standar 
format 
penomoran 
MAJOR.MINOR.PATCH.  
 
• 
Environment Hygiene: Kredensial rahasia (kunci API, password database) 
tidak boleh disimpan dalam kode sumber. Variabel dibaca dari sistem 
environment atau berkas .env lokal yang diabaikan oleh Git via .gitignore.

<!-- page 2 -->
LANGKAH-LANGKAH PRAKTIKUM 
 
Langkah 1: Setup Lingkungan dan Virtual Environment 
 
# Inisialisasi folder kerja 
# Pembuatan isolasi runtime virtual environment 
python3 -m venv .venv 
source .venv/bin/activate  # macOS / Linux 
# .venv\Scripts\activate   # Windows 
 
# Instalasi paket konfigurasi 
pip install python-dotenv 
 
Langkah 2: Konfigurasi Git Ignore dan Secrets Management 
Buat berkas .gitignore: 
 
Buat berkas template konfigurasi .env.example: 
_SECRET_KEY=kunci_rahasia_default_untuk_pengembangan 
Salin template menjadi file runtime sebenarnya .env: 
 
cp .env.example .env 
Buat modul pembaca konfigurasi app_config.py: 
ython 
# app_config.py 
import os 
from dotenv import load_dotenv 
 
# Memuat berkas .env 
load_dotenv() 
class AppSettings: 
    def __init__(self): 
        self.app_env = os.getenv("APP_ENV", "production") 
        self.app_port = int(os.getenv("APP_PORT", 8080)) 
        self.database_url = os.getenv("DATABASE_URL") 
        self.api_secret = os.getenv("API_SECRET_KEY") 
 
        if not self.database_url or not self.api_secret: 
            raise ValueError("Konfigurasi penting belum disetel pada file .env!") 
 
    def display_status(self): 
        print("=== STATUS KONFIGURASI SISTEM ===") 
        print(f"Environment : {self.app_env}") 
        print(f"Port Target : {self.app_port}") 
        print(f"DB Location : {self.database_url}") 
        print(f"Secret Mask : {self.api_secret[:3]}*** (Aman)") 
 
if __name__ == "__main__": 
    config = AppSettings() 
    config.display_status() 
 
Langkah 3: Alur Branching, Commit, dan Tagging 
Bash 
# Rekam commit awal 
git add .gitignore .env.example app_config.py

<!-- page 3 -->
git commit -m "chore: setup initial configuration and gitignore" 
git tag -a v1.0.0 -m "Release v1.0.0: Initial configuration module" 
 
# Buat branch fitur baru 
git checkout -b feat/config-enhancement 
# (Ubah atau tambahkan baris keterangan di app_config.py) 
git commit -am "feat: add secure masking to sensitive configuration logs" 
 
# Kembali ke main dan gabungkan secara no-fast-forward 
git checkout main 
git merge --no-ff feat/config-enhancement -m "merge: integrate feat/config-enhancement into 
main" 
git tag -a v1.1.0 -m "Release v1.1.0: Enhanced configuration logs"
