# 🎬 Demo Script - Network Monitoring Dashboard

## Persiapan Demo (5 menit)

### 1. Pastikan Server Running
```bash
# Terminal 1 - Backend
cd backend
source venv/bin/activate
uvicorn app.main:app --reload

# Terminal 2 - Frontend  
cd frontend
npm run dev
```

### 2. Buka Browser
- http://localhost:5173 (Dashboard)
- http://localhost:8000/docs (API Documentation - optional)

---

## 🎯 Demo Flow (10-15 menit)

### **Opening (1 menit)**
> "Saya akan demo Network Monitoring Dashboard yang saya buat. Ini adalah sistem monitoring jaringan real-time yang bisa memantau multiple servers, bandwidth, latency, dan generate alerts otomatis."

**Tunjukkan:**
- Dashboard utama dengan semua komponen

---

### **1. Real-time Monitoring (2 menit)**

**Aksi:**
1. Tunjukkan 4 stats cards di atas
2. Tunjukkan WebSocket indicator (hijau = connected)
3. Tunggu 10 detik, tunjukkan data berubah

**Narasi:**
> "Ini adalah real-time monitoring. Data update setiap 10 detik via WebSocket tanpa perlu refresh halaman. Anda bisa lihat:
> - Current bandwidth (upload + download)
> - Network latency dari ping ke servers
> - Jumlah servers yang online
> - Network uptime percentage
> 
> Semua ini dihitung real-time dari monitoring services di backend."

**Highlight:**
- WebSocket connection
- Real-time updates
- Background monitoring

---

### **2. Server Status & Metrics (2 menit)**

**Aksi:**
1. Scroll ke bagian "Server Status"
2. Tunjukkan detail setiap server (CPU, Memory, Uptime)
3. Jelaskan color coding (green/yellow/red)

**Narasi:**
> "Di sini kita lihat status detail setiap server:
> - Status: online (hijau), warning (kuning), offline (merah)
> - CPU usage dengan progress bar
> - Memory usage
> - Uptime percentage
> 
> Sistem melakukan ping dan collect metrics setiap 10 detik. Jika CPU atau memory melebihi threshold, status berubah jadi warning atau critical."

**Highlight:**
- Detailed server metrics
- Visual indicators
- Threshold-based status

---

### **3. Historical Data & Charts (2 menit)**

**Aksi:**
1. Tunjukkan Bandwidth Usage chart
2. Ubah time range: 1h → 24h → 7d
3. Tunjukkan Traffic Distribution pie chart

**Narasi:**
> "Semua metrics disimpan di database, jadi kita bisa lihat historical data:
> - Bandwidth usage over time (upload & download)
> - Bisa pilih time range: 1 jam, 24 jam, 7 hari, atau 30 hari
> - Traffic distribution menunjukkan breakdown traffic types
> 
> Data ini berguna untuk:
> - Capacity planning
> - Identify traffic patterns
> - Troubleshooting network issues"

**Highlight:**
- Time range selection
- Historical data visualization
- Data persistence

---

### **4. Alert System (2 menit)**

**Aksi:**
1. Tunjukkan "Recent Alerts" panel
2. Jika ada alert, jelaskan
3. Jika tidak ada, jelaskan bagaimana alert di-generate

**Narasi:**
> "Sistem memiliki alert system yang otomatis:
> - Critical alerts: CPU > 90%, Memory > 90%, Latency > 100ms, Server offline
> - Warning alerts: CPU > 70%, Memory > 70%, Latency > 50ms
> - Info alerts: System events
> 
> Alerts muncul real-time dan disimpan di database. User bisa lihat history alerts."

**Highlight:**
- Automatic alert generation
- Threshold-based detection
- Real-time notifications

---

### **5. Server Management (2 menit)**

**Aksi:**
1. Klik tombol "Servers" di header
2. Tunjukkan list servers
3. Klik "Add Server"
4. Tambah server baru (contoh: 8.8.8.8 - Google DNS)
5. Tunjukkan server langsung muncul di monitoring

**Narasi:**
> "User bisa manage servers yang ingin dimonitor:
> - Add new server dengan IP address
> - Remove server yang tidak perlu lagi
> - Sistem otomatis mulai monitoring server baru
> 
> Semua konfigurasi disimpan di database, jadi persist setelah restart."

**Highlight:**
- CRUD operations
- Automatic monitoring initialization
- Database persistence

---

### **6. Export Functionality (1 menit)**

**Aksi:**
1. Klik tombol "Export"
2. Tunjukkan file download
3. (Optional) Buka file CSV

**Narasi:**
> "User bisa export data untuk analisis lebih lanjut:
> - Export metrics ke CSV
> - Export stats ke JSON
> - Berguna untuk reporting atau analysis dengan tools lain"

**Highlight:**
- Data export
- CSV/JSON format
- Reporting capability

---

### **7. Technical Architecture (2 menit)**

**Aksi:**
1. Buka http://localhost:8000/docs (optional)
2. Tunjukkan API endpoints

**Narasi:**
> "Dari sisi technical:
> - **Backend**: FastAPI dengan Python, menggunakan async/await untuk concurrent monitoring
> - **Frontend**: React dengan TypeScript, real-time updates via WebSocket
> - **Database**: SQLite untuk dev, bisa upgrade ke PostgreSQL untuk production
> - **Monitoring**: Hybrid system - real monitoring dengan fallback ke simulated data
> 
> Arsitektur ini scalable dan bisa di-deploy ke production dengan beberapa improvements."

**Highlight:**
- Tech stack
- Architecture decisions
- Scalability

---

## 💡 Tips Saat Demo

### Do's ✅
1. **Jelaskan problem yang diselesaikan**: "Saya buat ini untuk monitoring network infrastructure..."
2. **Tunjukkan real-time aspect**: Tunggu beberapa detik untuk tunjukkan update
3. **Highlight technical decisions**: "Saya pilih WebSocket karena..."
4. **Mention challenges**: "Challenge-nya adalah..."
5. **Show code if asked**: Siapkan beberapa key files untuk ditunjukkan

### Don'ts ❌
1. Jangan terlalu cepat - beri waktu untuk audience melihat
2. Jangan terlalu technical - sesuaikan dengan audience
3. Jangan skip error handling - jika ada error, jelaskan bagaimana handle
4. Jangan lupa mention limitations - jujur tentang apa yang belum diimplementasi

---

## 🎤 Sample Narasi Lengkap (5 menit version)

> "Saya akan demo Network Monitoring Dashboard yang saya buat untuk monitoring infrastructure.
> 
> **Overview:**
> Dashboard ini memantau multiple servers secara real-time, tracking bandwidth, latency, CPU, memory, dan generate alerts otomatis.
> 
> **Real-time Monitoring:**
> Data update setiap 10 detik via WebSocket. Anda bisa lihat bandwidth, latency, dan server status yang update real-time tanpa refresh.
> 
> **Server Management:**
> User bisa add/remove servers yang ingin dimonitor. Sistem otomatis mulai monitoring server baru.
> 
> **Historical Data:**
> Semua metrics disimpan, jadi bisa lihat trends dalam berbagai time range - 1 jam sampai 30 hari.
> 
> **Alert System:**
> Sistem otomatis generate alerts jika CPU > 90%, memory > 90%, atau latency tinggi.
> 
> **Technical:**
> Backend pakai FastAPI dengan async monitoring, frontend React dengan WebSocket untuk real-time, database SQLite yang bisa scale ke PostgreSQL.
> 
> **Next Steps:**
> Bisa dikembangkan dengan authentication, SNMP monitoring, notification system, dan machine learning untuk predictive analytics."

---

## ❓ Anticipated Questions & Answers

**Q: "Kenapa pilih FastAPI?"**
> "FastAPI dipilih karena native async support yang penting untuk concurrent monitoring, automatic API docs, dan WebSocket support yang mudah."

**Q: "Bagaimana handle banyak servers?"**
> "Sistem pakai asyncio untuk ping semua servers secara parallel. Untuk scale lebih besar, bisa pakai task queue seperti Celery."

**Q: "Data akurat?"**
> "Multiple ping attempts untuk average latency, error handling untuk detect issues, dan alert jika metrics anomali."

**Q: "Bisa deploy production?"**
> "Ya, dengan beberapa improvements: PostgreSQL untuk database, authentication, HTTPS, dan monitoring untuk health checks."

---

## 📊 Key Metrics to Mention

- **Monitoring Interval**: 10 seconds (configurable)
- **API Response Time**: < 100ms
- **WebSocket Latency**: < 50ms
- **Concurrent Monitoring**: All servers in parallel
- **Database**: Efficient time-series storage

---

**Good luck dengan demo! 🚀**
