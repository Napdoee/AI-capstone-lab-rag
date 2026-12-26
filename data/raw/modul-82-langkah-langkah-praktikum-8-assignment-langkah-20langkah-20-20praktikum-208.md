---
source: moodle-prac.labsi.web.id/course-82/langkah-langkah-praktikum-8-assignment-LANGKAH-_20LANGKAH_20_20PRAKTIKUM_208.pdf
type: modul
course_id: 82
title: langkah-langkah-praktikum-8-assignment-LANGKAH-_20LANGKAH_20_20PRAKTIKUM_208
pages: 3
---

# langkah-langkah-praktikum-8-assignment-LANGKAH-_20LANGKAH_20_20PRAKTIKUM_208

<!-- page 1 -->
MODUL 
PRAKTIKUM 
8: 
AI 
RESILIENCE 
& 
OBSERVABILITY: 
TIMEOUT, 
EXPONENTIAL 
BACKOFF RETRY, FALLBACK, DAN LOGGING 
1. Deskripsi 
Layanan kecerdasan buatan eksternal memiliki karakteristik unreliable: sering 
mengalami lonjakan latensi, kuota habis (HTTP 429 Too Many Requests), hingga 
downtime sementara. Modul ini melatih mahasiswa membangun daya tahan sistem 
(system resilience) melalui teknik Exponential Backoff Retry, batas waktu (timeout), 
pengalihan otomatis (graceful degradation / fallback), serta audit sistem berbasis 
Structured Logging.  
 
 
• 
Perangkat Lunak / Tools: Python 3.11+, Modul Logging Python, VS Code.  
 
• 
Aturan Penggunaan AI: Praktikan dilarang membuat perulangan retry tanpa 
batas jeda (infinite retry loops) yang dapat mengakibatkan insiden denial-of-
service terhadap server penyedia.  
 
2. Syarat Kompetensi 
• 
Memahami modul integrasi AI (Modul 7) dan pengelolaan exception di Python.  
 
3. Standar Kompetensi 
• 
Mampu menerapkan algoritma Exponential Backoff untuk percobaan ulang 
pemanggilan API.  
 
• 
Mampu merancang mekanisme Fallback agar antarmuka pengguna tetap 
menerima respon wajar saat layanan AI padam total.  
 
• 
Mampu mengonfigurasi Structured JSON Logging untuk observabilitas dan 
penelusuran kegagalan transaksi.  
 
4. Dasar Teori 
• 
Exponential Backoff: Pola penundaan pengiriman ulang permintaan dengan 
mengalikan waktu jeda secara bertahap (𝑑𝑒𝑙𝑎𝑦= 𝑖𝑛𝑖𝑡𝑖𝑎𝑙× 𝑓𝑎𝑐𝑡𝑜𝑟𝑎𝑡𝑡𝑒𝑚𝑝𝑡). Pola 
ini memberi kesempatan bagi server target untuk memulihkan kapasitas beban 
komputasinya.  
 
• 
Graceful Fallback: Pola di mana kegagalan primer tidak berakhir dengan 
crash sistem, melainkan dialihkan ke penyedia sekunder atau logika rule-based 
sederhana.  
 
• 
Structured Logging: Pencatatan riwayat transaksi dalam format seragam 
(misal: JSON) yang memudahkan pengindeksan metrik kesalahan sistem oleh 
alat analitik produksi.  
 
5. LANGKAH-LANGKAH PRAKTIKUM 
 
Buat berkas resilience_engine.py:

<!-- page 2 -->
Python 
# resilience_engine.py 
import time 
import logging 
import random 
from typing import Callable, Any 
 
# 1. Konfigurasi Logging Terstruktur JSON 
logging.basicConfig( 
    level=logging.INFO, 
    format='{"timestamp": "%(asctime)s", "level": "%(levelname)s", "log": %(message)s}' 
) 
logger = logging.getLogger("ResilienceLogger") 
 
class RateLimitError(Exception): 
    pass 
 
# 2. Decorator Retry dengan Jeda Eksponensial 
def retry_with_backoff(max_retries: int = 3, initial_delay: float = 0.5, factor: float = 2.0): 
    def decorator(func: Callable): 
        def wrapper(*args, **kwargs) -> Any: 
            delay = initial_delay 
            for attempt in range(1, max_retries + 1): 
                try: 
                    return func(*args, **kwargs) 
                except RateLimitError as exc: 
                    logger.warning( 
                        f'{{"event": "retry_attempt", "attempt": {attempt}, "delay_sec": {delay}, "detail": 
"{str(exc)}"}}' 
                    ) 
                    if attempt == max_retries: 
                        logger.error(f'{{"event": "max_retries_exceeded", "action": "{func.__name__}"}}') 
                        raise exc 
                    time.sleep(delay) 
                    delay *= factor 
        return wrapper 
    return decorator 
 
# 3. Simulator Pemanggil AI yang Rentan Gangguan 
class FlakyAICore: 
    def __init__(self, failure_rate: float = 0.7): 
        self.failure_rate = failure_rate 
 
    @retry_with_backoff(max_retries=3, initial_delay=0.5, factor=2.0) 
    def call_remote_inference(self, prompt: str) -> str: 
        # Simulasi gangguan koneksi atau kuota token 
        if random.random() < self.failure_rate: 
            raise RateLimitError("HTTP 429: Server AI sibuk / kuota limit tercapai!") 
        return f"Jawaban Cerdas AI untuk topik: '{prompt}'" 
 
# 4. Service dengan Mekanisme Fallback 
class ResilientService: 
    def __init__(self, ai_core: FlakyAICore): 
        self.ai_core = ai_core

<!-- page 3 -->
def _fallback_rule_based(self, prompt: str) -> str: 
        logger.info(f'{{"event": "fallback_activated", "reason": "ai_down", "prompt": "{prompt}"}}') 
        return "Respon Darurat Sistem: Layanan analisis cerdas sedang mengalami pemeliharaan 
rutin." 
 
    def execute(self, prompt: str) -> str: 
        t_start = time.time() 
        try: 
            res = self.ai_core.call_remote_inference(prompt) 
            duration = (time.time() - t_start) * 1000 
            logger.info(f'{{"event": "inference_success", "latency_ms": {duration:.2f}}}') 
            return res 
        except Exception as e: 
            duration = (time.time() - t_start) * 1000 
            logger.error(f'{{"event": "inference_failed", "latency_ms": {duration:.2f}, "error": "{str(e)}"}}') 
            return self._fallback_rule_based(prompt) 
 
if __name__ == "__main__": 
    core = FlakyAICore(failure_rate=0.8) # 80% kemungkinan gagal 
    system = ResilientService(core) 
 
    for i in range(1, 4): 
        print(f"\n--- Percobaan Eksekusi #{i} ---") 
        output = system.execute(f"Prompt Diagnostik #{i}") 
        print(f"Hasil Diterima Pengguna: {output}")
