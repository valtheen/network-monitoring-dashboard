# Network Monitoring Dashboard

A comprehensive network monitoring dashboard built with FastAPI (backend) and React TypeScript (frontend) for real-time network performance and server monitoring.

## Features

- **Real-time Monitoring**: WebSocket-based real-time updates for network metrics
- **Bandwidth Tracking**: Monitor upload and download speeds
- **Latency Monitoring**: Ping-based latency measurement
- **Server Status**: Monitor CPU, memory, and uptime for multiple servers
- **Alert System**: Automatic alerts for anomalies and threshold violations
- **Historical Data**: View metrics over different time periods (1h, 24h, 7d, 30d)
- **Traffic Analysis**: Visualize network traffic distribution

## Tech Stack

### Backend
- FastAPI (Python)
- SQLAlchemy (Database ORM)
- SQLite (Development database)
- WebSocket for real-time updates
- psutil for system metrics
- Background monitoring tasks

### Frontend
- React 18 with TypeScript
- Vite (Build tool)
- Tailwind CSS (Styling)
- Recharts (Data visualization)
- Lucide React (Icons)
- WebSocket client for real-time updates

## Project Structure

```
NetworkProject/
├── backend/          # FastAPI backend
│   ├── app/
│   │   ├── api/      # API routes and WebSocket
│   │   ├── models/   # Database models
│   │   ├── services/ # Monitoring services
│   │   └── utils/    # Utility functions
│   └── requirements.txt
├── frontend/         # React frontend
│   ├── src/
│   │   ├── components/  # React components
│   │   ├── hooks/       # Custom hooks
│   │   ├── services/    # API client
│   │   └── types/       # TypeScript types
│   └── package.json
└── README.md
```

## Setup Instructions

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the server:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- API: http://localhost:8000
- Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Run the development server:
```bash
npm run dev
```

The frontend will be available at http://localhost:5173

## Usage

1. Start the backend server first
2. Start the frontend development server
3. Open http://localhost:5173 in your browser
4. The dashboard will automatically connect to the backend and start monitoring

## Default Servers

The backend creates 5 default servers for demo purposes:
- Web Server 1 (192.168.1.10)
- Database Server (192.168.1.20)
- API Server (192.168.1.30)
- Storage Server (192.168.1.40)
- Mail Server (192.168.1.50)

## API Endpoints

- `GET /api/servers` - List all servers
- `POST /api/servers` - Add new server
- `GET /api/servers/{id}` - Get server details
- `DELETE /api/servers/{id}` - Delete server
- `GET /api/metrics` - Get metrics
- `GET /api/alerts` - Get alerts
- `GET /api/stats` - Get dashboard statistics
- `GET /api/bandwidth-history` - Get bandwidth history
- `GET /api/latency-history` - Get latency history
- `GET /api/traffic-distribution` - Get traffic distribution
- `WS /ws` - WebSocket for real-time updates

## Configuration

Edit `backend/app/config.py` to customize:
- Monitoring intervals
- Alert thresholds
- Database settings
- CORS origins

## Development

### Backend
- The backend uses SQLite by default for easy setup
- Monitoring runs in background tasks
- WebSocket broadcasts updates every 10 seconds

### Frontend
- Uses Vite for fast development
- Hot module replacement enabled
- TypeScript for type safety

## License

MIT
