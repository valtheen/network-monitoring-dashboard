"""WebSocket endpoint for real-time updates."""
from fastapi import WebSocket, WebSocketDisconnect, Depends
from sqlalchemy.orm import Session
from typing import Dict, List
import json
import asyncio
from datetime import datetime

from app.database import get_db
from app.services.monitor_service import MonitorService
from app.models.server import Server


class ConnectionManager:
    """Manages WebSocket connections."""
    
    def __init__(self):
        self.active_connections: List[WebSocket] = []
        self.monitor_service: MonitorService = None
        self.monitoring_task = None
    
    async def connect(self, websocket: WebSocket):
        """Accept a new WebSocket connection."""
        await websocket.accept()
        self.active_connections.append(websocket)
    
    def disconnect(self, websocket: WebSocket):
        """Remove a WebSocket connection."""
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
    
    async def send_personal_message(self, message: str, websocket: WebSocket):
        """Send message to a specific connection."""
        try:
            await websocket.send_text(message)
        except Exception:
            self.disconnect(websocket)
    
    async def broadcast(self, message: Dict):
        """Broadcast message to all connected clients."""
        disconnected = []
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except Exception:
                disconnected.append(connection)
        
        # Remove disconnected clients
        for conn in disconnected:
            self.disconnect(conn)
    
    def set_monitor_service(self, monitor_service: MonitorService):
        """Set the monitor service."""
        self.monitor_service = monitor_service
    
    async def start_monitoring(self, db: Session):
        """Start background monitoring and broadcasting."""
        if not self.monitor_service:
            return
        
        from app.database import SessionLocal
        from app.api.routes import get_dashboard_stats, get_servers, get_server_status, get_alerts
        
        while True:
            try:
                # Create new session for this cycle
                db_session = SessionLocal()
                try:
                    # Monitor all servers
                    results = await self.monitor_service.monitor_all_servers()
                    
                    # Get updated stats
                    stats = get_dashboard_stats(db=db_session)
                    servers = get_servers(db=db_session)
                    
                    # Get server statuses
                    server_statuses = []
                    for server in servers:
                        status = get_server_status(server.id, db=db_session)
                        server_statuses.append(status)
                    
                    # Get recent alerts
                    alerts = get_alerts(limit=10, resolved=False, db=db_session)
                    
                    # Broadcast update
                    update = {
                        "type": "update",
                        "timestamp": datetime.now().isoformat(),
                        "stats": {
                            "current_bandwidth": stats.current_bandwidth,
                            "network_latency": stats.network_latency,
                            "servers_online": stats.servers_online,
                            "total_servers": stats.total_servers,
                            "network_uptime": stats.network_uptime,
                            "active_alerts": stats.active_alerts
                        },
                        "servers": [
                            {
                                "id": s["id"],
                                "name": s["name"],
                                "ip": s["ip"],
                                "status": s["status"],
                                "cpu": s["cpu"],
                                "memory": s["memory"],
                                "uptime": s["uptime"]
                            }
                            for s in server_statuses
                        ],
                        "alerts": [
                            {
                                "id": a.id,
                                "type": a.type,
                                "message": a.message,
                                "time": a.timestamp.isoformat()
                            }
                            for a in alerts
                        ]
                    }
                    
                    await self.broadcast(update)
                finally:
                    db_session.close()
                
                # Wait before next monitoring cycle
                await asyncio.sleep(10)  # Monitor every 10 seconds
                
            except Exception as e:
                print(f"Error in monitoring broadcast: {e}")
                await asyncio.sleep(10)


manager = ConnectionManager()


async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time updates."""
    await manager.connect(websocket)
    try:
        while True:
            # Keep connection alive and wait for client messages
            data = await websocket.receive_text()
            # Echo back or handle client messages if needed
            await manager.send_personal_message(f"Message received: {data}", websocket)
    except WebSocketDisconnect:
        manager.disconnect(websocket)


# Create router for WebSocket
from fastapi import APIRouter
router = APIRouter()


@router.websocket("/ws")
async def websocket_route(websocket: WebSocket):
    """WebSocket route."""
    await websocket_endpoint(websocket)
