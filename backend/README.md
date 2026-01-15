# Network Monitoring Dashboard - Backend

Backend API untuk Network Monitoring Dashboard menggunakan FastAPI.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the server:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

3. API Documentation akan tersedia di:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API Endpoints

- `GET /api/servers` - List semua servers
- `POST /api/servers` - Add new server
- `GET /api/servers/{id}` - Get server details
- `DELETE /api/servers/{id}` - Delete server
- `GET /api/metrics` - Get metrics
- `GET /api/alerts` - Get alerts
- `GET /api/stats` - Get dashboard stats
- `GET /api/bandwidth-history` - Get bandwidth history
- `GET /api/latency-history` - Get latency history
- `GET /api/traffic-distribution` - Get traffic distribution
- `WS /ws` - WebSocket untuk real-time updates

## Configuration

Edit `app/config.py` untuk mengubah settings atau buat file `.env`:

```
DATABASE_URL=sqlite:///./network_monitor.db
MONITORING_INTERVAL=10
API_HOST=0.0.0.0
API_PORT=8000
```
