---
source: moodle-prac.labsi.web.id/course-82/langkah-langkah-praktikum-7-assignment-LANGKAH-LANGKAH_20PRAKTIKUM_207.pdf
type: modul
course_id: 82
title: langkah-langkah-praktikum-7-assignment-LANGKAH-LANGKAH_20PRAKTIKUM_207
pages: 3
---

# langkah-langkah-praktikum-7-assignment-LANGKAH-LANGKAH_20PRAKTIKUM_207

<!-- page 1 -->
MODUL PRAKTIKUM 7: AI INTEGRATION: ADAPTER 
PATTERN, STRUCTURED OUTPUT, DAN SECRET 
MANAGEMENT 
1. Deskripsi 
Modul ini melatih mahasiswa mengintegrasikan model/layanan kecerdasan buatan 
(Artificial Intelligence / Large Language Model) ke dalam sistem backend secara 
profesional. Fokus praktikum diletakkan pada penggunaan Adapter Pattern untuk 
mengisolasi dependensi vendor AI (vendor decoupling), proteksi token rahasia (secret 
management), serta penegakan format keluaran terstruktur (Structured JSON Output) 
menggunakan Pydantic.  
 
 
• 
Perangkat Lunak / Tools: Python 3.11+, Pydantic v2, Python-dotenv, VS 
Code.  
 
• 
Aturan Penggunaan AI: Praktikan dilarang menyematkan API Key asli 
langsung di dalam skrip source code. Kunci wajib dibaca dari berkas 
lingkungan .env.  
 
2. Syarat Kompetensi 
• 
Menguasai Interface berbasis ABC (Modul 1) dan DIP (Modul 3).  
 
• 
Memahami manipulasi format data JSON dan Pydantic schemas.  
 
3. Standar Kompetensi 
• 
Mampu merancang Adapter Layer yang memisahkan logika aplikasi utama 
dari SDK vendor penyedia layanan AI.  
 
• 
Mampu memaksa model AI menghasilkan format keluaran data terstruktur 
yang tervalidasi skema deklaratif.  
 
• 
Mampu mengelola dan menyamarkan kunci autentikasi AI secara aman.  
 
4. Dasar Teori 
Menautkan SDK vendor AI secara langsung pada modul utama menyebabkan kode 
rapuh terhadap perubahan versi SDK atau perpindahan vendor.  
 
 
• 
Adapter Pattern: Pola desain struktural yang memungkinkan antarmuka 
yang tidak kompatibel bekerja bersama. Dengan mendefinisikan interface 
umum IAIService, kita dapat mengganti penyedia dari mock lokal ke cloud 
provider secara transparan.  
 
• 
Structured Output Validation: Output teks bebas dari AI rentan terhadap 
halusinasi sintaks. Backend aplikasi memerlukan kepastian skema JSON yang 
dapat langsung dipetakan ke dalam entitas data sistem.

<!-- page 2 -->
LANGKAH LANGKAH PRAKTIKUM 
 
Susun struktur folder: 
demo.py 
Buat skema keluaran pada schemas.py: 
 
 
Python 
# schemas.py 
from pydantic import BaseModel, Field 
from typing import List 
 
class FeedbackAnalysis(BaseModel): 
    sentiment: str = Field(..., description="POSITIF, NEGATIF, atau NETRAL") 
    skor_kepercayaan: float = Field(..., ge=0.0, le=1.0) 
    topik_utama: List[str] = Field(default_factory=list) 
    rekomendasi_tindakan: str = Field(..., min_length=5) 
Buat antarmuka dan implementasi adapter pada adapters.py: 
 
 
Python 
# adapters.py 
from abc import ABC, abstractmethod 
import json 
from schemas import FeedbackAnalysis 
 
class IAIServiceAdapter(ABC): 
    @abstractmethod 
    def analisa_feedback(self, teks_feedback: str) -> FeedbackAnalysis: 
        """Mengirim prompt ke AI dan mengembalikan objek terstruktur valid""" 
        pass 
 
# 1. Local Mock Adapter (Untuk Pengujian Offline Tanpa Kuota API) 
class MockAIServiceAdapter(IAIServiceAdapter): 
    def analisa_feedback(self, teks_feedback: str) -> FeedbackAnalysis: 
        is_negatif = any(kata in teks_feedback.lower() for kata in ["kecewa", "sulit", "buruk", "lambat"]) 
        dummy_json = { 
            "sentiment": "NEGATIF" if is_negatif else "POSITIF", 
            "skor_kepercayaan": 0.92, 
            "topik_utama": ["Infrastruktur Lab", "Koneksi Jaringan"] if is_negatif else ["Materi 
Perkuliahan"], 
            "rekomendasi_tindakan": "Perbaiki koneksi jaringan laboratorium." if is_negatif else 
"Pertahankan kualitas materi." 
        } 
        # Validasi otomatis via Pydantic 
        return FeedbackAnalysis(**dummy_json) 
 
# 2. Cloud External Adapter (Simulasi Panggilan Vendor Eksternal Berbasis Token) 
class CloudVendorAIAdapter(IAIServiceAdapter): 
    def __init__(self, api_key: str): 
        self._api_key = api_key 
        if not self._api_key: 
            raise ValueError("Kunci API vendor tidak boleh kosong!") 
 
    def analisa_feedback(self, teks_feedback: str) -> FeedbackAnalysis: 
        print(f"[CloudVendorAdapter] Mengontak server AI dengan kredensial: {self._api_key[:4]}***")

<!-- page 3 -->
# Simulasi respons string JSON terstruktur dari AI Server 
        raw_ai_payload = """ 
        { 
            "sentiment": "POSITIF", 
            "skor_kepercayaan": 0.88, 
            "topik_utama": ["Penjelasan Dosen", "Sistematika Modul"], 
            "rekomendasi_tindakan": "Berikan materi pengayaan untuk topik lanjutan." 
        } 
        """ 
        data_dict = json.loads(raw_ai_payload) 
        return FeedbackAnalysis.model_validate(data_dict) 
Buat service domain dan skrip eksekusi pada services.py dan demo.py: 
 
 
Python 
# services.py 
from adapters import IAIServiceAdapter 
from schemas import FeedbackAnalysis 
 
class AkademikFeedbackService: 
    def __init__(self, ai_adapter: IAIServiceAdapter): 
        self._ai_adapter = ai_adapter 
 
    def proses_evaluasi(self, nim: str, catatan: str) -> dict: 
        analisa: FeedbackAnalysis = self._ai_adapter.analisa_feedback(catatan) 
        return { 
            "nim": nim, 
            "hasil_ai": analisa.model_dump(), 
            "status": "SELESAI_DIANALISIS" 
        } 
Python 
# demo.py 
from adapters import MockAIServiceAdapter, CloudVendorAIAdapter 
from services import AkademikFeedbackService 
 
if __name__ == "__main__": 
    print("=== PENGUJIAN 1: LOCAL MOCK ADAPTER ===") 
    mock_engine = MockAIServiceAdapter() 
    service1 = AkademikFeedbackService(ai_adapter=mock_engine) 
    res1 = service1.proses_evaluasi("609001", "Fasilitas komputer lab sangat lambat dan 
mengecewakan.") 
    print(res1) 
 
    print("\n=== PENGUJIAN 2: CLOUD VENDOR ADAPTER ===") 
    vendor_engine = CloudVendorAIAdapter(api_key="sk-UIN2026AlauddinSecretKey") 
    service2 = AkademikFeedbackService(ai_adapter=vendor_engine) 
    res2 = service2.proses_evaluasi("609002", "Dosen memberikan penjelasan dengan sangat 
runtut.") 
    print(res2)
