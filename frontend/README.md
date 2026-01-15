# Network Monitoring Dashboard - Frontend

React TypeScript frontend for the Network Monitoring Dashboard.

## Setup

1. Install dependencies:
```bash
npm install
```

2. Run development server:
```bash
npm run dev
```

3. Build for production:
```bash
npm run build
```

## Features

- Real-time dashboard updates via WebSocket
- Server management (add/remove servers)
- Historical data visualization
- Export functionality (CSV/JSON)
- Responsive design with Tailwind CSS

## Environment Variables

Create a `.env` file (optional):
```
VITE_API_URL=http://localhost:8000
VITE_WS_URL=ws://localhost:8000/ws
```

## Tech Stack

- React 18
- TypeScript
- Vite
- Tailwind CSS
- Recharts
- Lucide React
