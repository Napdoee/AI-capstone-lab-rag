---
source: moodle-prac.labsi.web.id/course-82/langkah-langkah-praktikum-9-assignment-Langkah_20-_20Langkah_20Praktikum_209.pdf
type: modul
course_id: 82
title: langkah-langkah-praktikum-9-assignment-Langkah_20-_20Langkah_20Praktikum_209
pages: 3
---

# langkah-langkah-praktikum-9-assignment-Langkah_20-_20Langkah_20Praktikum_209

<!-- page 1 -->
MODUL PRAKTIKUM 9: KOMUNIKASI REAL-TIME 
DATA DENGAN PROTOKOL WEBSOCKET 
1. Deskripsi 
Modul ini membahas pengembangan saluran komunikasi data dua arah (full-duplex) 
berlatensi rendah secara real-time menggunakan protokol WebSocket. Mahasiswa 
akan membangun server WebSocket menggunakan FastAPI, mengelola kolam 
multikoneksi aktif (connection pool/manager), menyiarkan event data (broadcasting), 
serta mengimplementasikan protokol keandalan koneksi berbasis deteksi detak 
jantung (Ping/Pong Heartbeat).  
 
 
• 
Perangkat Lunak / Tools: Python 3.11+, FastAPI, Uvicorn, Websockets 
client / Python Client.  
 
• 
Aturan Penggunaan AI: Praktikan dilarang menyalin langsung implementasi 
WebSocket tanpa mendefinisikan event schema contract (format pesan 
JSON) yang disepakati antara client dan server.  
 
2. Syarat Kompetensi 
• 
Memahami konsep dasar asinkron (async/await) di Python.  
 
• 
Menguasai dasar routing FastAPI (Modul 6).  
 
3. Standar Kompetensi 
• 
Mampu merancang antarmuka WebSocket endpoint di FastAPI.  
 
• 
Mampu mengelola siklus hidup koneksi (handshake, connect, disconnect) 
pada Connection Manager.  
 
• 
Mampu mengimplementasikan pertukaran data dua arah dan protokol deteksi 
koneksi mati (heartbeat).  
 
4. Dasar Teori 
• 
Protokol WebSocket: Beroperasi di atas koneksi TCP tunggal yang 
persisten. Berbeda dengan HTTP yang harus membuka-tutup koneksi setiap 
kali request dijalankan, WebSocket mempertahankan sambungan terbuka 
sehingga data dapat dikirim oleh server ke client sewaktu-waktu tanpa 
didahului request (server push).  
 
• 
Connection Lifecycle: Dimulai dari negosiasi handshake melalui HTTP, 
peningkatan protokol (Upgrade header), komunikasi aktif, hingga terminasi 
koneksi.  
 
• 
Heartbeat (Ping/Pong): Mekanisme periodik ringan untuk memvalidasi 
bahwa koneksi fisik jaringan masih hidup dan mendeteksi kondisi half-open 
connection akibat putus jaringan sepihak.  
 
5. LANGKAH – LANGKAH PRAKTIKUM

<!-- page 2 -->
Langkah 1: Membangun WebSocket Server 
Buat berkas ws_server.py: 
 
 
Python 
# ws_server.py 
from fastapi import FastAPI, WebSocket, WebSocketDisconnect 
from typing import Dict 
import json 
import asyncio 
 
app = FastAPI(title="Real-time Academic Stream") 
 
class ConnectionManager: 
    def __init__(self): 
        self.active_connections: Dict[str, WebSocket] = {} 
 
    async def connect(self, client_id: str, websocket: WebSocket): 
        await websocket.accept() 
        self.active_connections[client_id] = websocket 
        await self.broadcast({ 
            "event": "USER_JOINED", 
            "client_id": client_id, 
            "total": len(self.active_connections) 
        }) 
 
    def disconnect(self, client_id: str): 
        if client_id in self.active_connections: 
            del self.active_connections[client_id] 
 
    async def send_personal(self, client_id: str, message: dict): 
        if client_id in self.active_connections: 
            await self.active_connections[client_id].send_text(json.dumps(message)) 
 
    async def broadcast(self, message: dict): 
        payload = json.dumps(message) 
        for ws in list(self.active_connections.values()): 
            try: 
                await ws.send_text(payload) 
            except Exception: 
                pass 
 
manager = ConnectionManager() 
 
@app.websocket("/ws/{client_id}") 
async def websocket_endpoint(websocket: WebSocket, client_id: str): 
    await manager.connect(client_id, websocket) 
    try: 
        while True: 
            raw_text = await websocket.receive_text() 
            data = json.loads(raw_text) 
            action = data.get("action") 
 
            if action == "PING": 
                # Balasan Heartbeat

<!-- page 3 -->
await manager.send_personal(client_id, {"action": "PONG", "time": data.get("time")}) 
            elif action == "BROADCAST_CHAT": 
                await manager.broadcast({ 
                    "event": "CHAT_MESSAGE", 
                    "sender": client_id, 
                    "text": data.get("text") 
                }) 
    except WebSocketDisconnect: 
        manager.disconnect(client_id) 
        await manager.broadcast({ 
            "event": "USER_LEFT", 
            "client_id": client_id, 
            "total": len(manager.active_connections) 
        }) 
Langkah 2: Membangun Client Simulator dengan Heartbeat 
Buat berkas ws_client.py: 
 
 
Python 
# ws_client.py 
import asyncio 
import websockets 
import json 
import time 
 
async def run_client(client_id: str): 
    uri = f"ws://127.0.0.1:8000/ws/{client_id}" 
    print(f"[*] Menghubungi endpoint: {uri}") 
     
    async with websockets.connect(uri) as ws: 
        print(f"[+] Berhasil terkoneksi sebagai '{client_id}'.") 
 
        # Background task untuk mengirim Heartbeat PING setiap 3 detik 
        async def heartbeat_sender(): 
            while True: 
                await asyncio.sleep(3) 
                ping_msg = {"action": "PING", "time": time.time()} 
                await ws.send(json.dumps(ping_msg)) 
 
        hb_task = asyncio.create_task(heartbeat_sender()) 
 
        # Task untuk mendengarkan pesan dari server 
        try: 
            while True: 
                msg = await ws.recv() 
                print(f"<- [DITERIMA]: {msg}") 
        finally: 
            hb_task.cancel() 
 
if __name__ == "__main__": 
    # Jalankan client 
    asyncio.run(run_client("mhs_609001"))
