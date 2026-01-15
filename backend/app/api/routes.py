"""REST API routes."""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List, Optional
from datetime import datetime, timedelta
from pydantic import BaseModel

from app.database import get_db
from app.models.server import Server
from app.models.metric import Metric
from app.models.alert import Alert
from app.utils.data_generator import DataGenerator

router = APIRouter(prefix="/api", tags=["api"])
data_generator = DataGenerator()


# Pydantic models for request/response
class ServerCreate(BaseModel):
    name: str
    ip_address: str


class ServerResponse(BaseModel):
    id: int
    name: str
    ip_address: str
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True


class MetricResponse(BaseModel):
    id: int
    server_id: int
    timestamp: datetime
    bandwidth_upload: float
    bandwidth_download: float
    latency: float
    cpu_usage: float
    memory_usage: float
    
    class Config:
        from_attributes = True


class AlertResponse(BaseModel):
    id: int
    server_id: Optional[int]
    type: str
    message: str
    timestamp: datetime
    resolved: bool
    
    class Config:
        from_attributes = True


class DashboardStats(BaseModel):
    current_bandwidth: float
    network_latency: float
    servers_online: int
    total_servers: int
    network_uptime: float
    active_alerts: int


@router.get("/servers", response_model=List[ServerResponse])
def get_servers(db: Session = Depends(get_db)):
    """Get all servers."""
    servers = db.query(Server).order_by(Server.created_at.desc()).all()
    return servers


@router.post("/servers", response_model=ServerResponse)
def create_server(server: ServerCreate, db: Session = Depends(get_db)):
    """Create a new server for monitoring."""
    # Check if server with same IP already exists
    existing = db.query(Server).filter(Server.ip_address == server.ip_address).first()
    if existing:
        raise HTTPException(status_code=400, detail="Server with this IP address already exists")
    
    db_server = Server(
        name=server.name,
        ip_address=server.ip_address,
        status="offline"
    )
    db.add(db_server)
    db.commit()
    db.refresh(db_server)
    return db_server


@router.get("/servers/{server_id}", response_model=ServerResponse)
def get_server(server_id: int, db: Session = Depends(get_db)):
    """Get server by ID."""
    server = db.query(Server).filter(Server.id == server_id).first()
    if not server:
        raise HTTPException(status_code=404, detail="Server not found")
    return server


@router.delete("/servers/{server_id}")
def delete_server(server_id: int, db: Session = Depends(get_db)):
    """Delete a server."""
    server = db.query(Server).filter(Server.id == server_id).first()
    if not server:
        raise HTTPException(status_code=404, detail="Server not found")
    db.delete(server)
    db.commit()
    return {"message": "Server deleted successfully"}


@router.get("/metrics", response_model=List[MetricResponse])
def get_metrics(
    period: str = Query("24h", description="Time period: 1h, 24h, 7d, 30d"),
    server_id: Optional[int] = Query(None, description="Filter by server ID"),
    db: Session = Depends(get_db)
):
    """Get metrics for a time period."""
    # Calculate time range
    now = datetime.now()
    if period == "1h":
        start_time = now - timedelta(hours=1)
    elif period == "24h":
        start_time = now - timedelta(hours=24)
    elif period == "7d":
        start_time = now - timedelta(days=7)
    elif period == "30d":
        start_time = now - timedelta(days=30)
    else:
        start_time = now - timedelta(hours=24)
    
    query = db.query(Metric).filter(Metric.timestamp >= start_time)
    
    if server_id:
        query = query.filter(Metric.server_id == server_id)
    
    metrics = query.order_by(Metric.timestamp.asc()).all()
    return metrics


@router.get("/alerts", response_model=List[AlertResponse])
def get_alerts(
    limit: int = Query(10, description="Maximum number of alerts"),
    resolved: Optional[bool] = Query(False, description="Filter by resolved status"),
    db: Session = Depends(get_db)
):
    """Get recent alerts."""
    query = db.query(Alert)
    
    if resolved is not None:
        query = query.filter(Alert.resolved == resolved)
    
    alerts = query.order_by(Alert.timestamp.desc()).limit(limit).all()
    return alerts


@router.get("/stats", response_model=DashboardStats)
def get_dashboard_stats(db: Session = Depends(get_db)):
    """Get dashboard statistics."""
    # Get latest metrics
    latest_metric = db.query(Metric).order_by(desc(Metric.timestamp)).first()
    
    # Get server stats
    servers = db.query(Server).all()
    total_servers = len(servers)
    servers_online = len([s for s in servers if s.status == "online"])
    
    # Get active alerts
    active_alerts = db.query(Alert).filter(Alert.resolved == False).count()
    
    # Calculate stats
    if latest_metric:
        current_bandwidth = latest_metric.bandwidth_download + latest_metric.bandwidth_upload
        network_latency = latest_metric.latency
    else:
        # Use simulated data if no metrics
        bandwidth = data_generator.generate_bandwidth()
        current_bandwidth = bandwidth["download"] + bandwidth["upload"]
        network_latency = data_generator.generate_latency()
    
    # Calculate uptime (simplified - based on online servers)
    if total_servers > 0:
        network_uptime = (servers_online / total_servers) * 100
    else:
        network_uptime = 0.0
    
    return DashboardStats(
        current_bandwidth=round(current_bandwidth, 2),
        network_latency=round(network_latency, 2),
        servers_online=servers_online,
        total_servers=total_servers,
        network_uptime=round(network_uptime, 1),
        active_alerts=active_alerts
    )


@router.get("/bandwidth-history")
def get_bandwidth_history(
    period: str = Query("24h", description="Time period: 1h, 24h, 7d, 30d"),
    server_id: Optional[int] = Query(None, description="Filter by server ID"),
    db: Session = Depends(get_db)
):
    """Get bandwidth history formatted for charts."""
    metrics = get_metrics(period=period, server_id=server_id, db=db)
    
    # Format for chart
    chart_data = []
    for metric in metrics:
        chart_data.append({
            "time": metric.timestamp.strftime("%H:%M"),
            "upload": metric.bandwidth_upload,
            "download": metric.bandwidth_download
        })
    
    # If no data, return simulated data
    if not chart_data:
        if period == "1h":
            hours = 1
        elif period == "24h":
            hours = 24
        elif period == "7d":
            hours = 168
        elif period == "30d":
            hours = 720
        else:
            hours = 24
        chart_data = data_generator.generate_historical_bandwidth(hours)
    
    return chart_data


@router.get("/latency-history")
def get_latency_history(
    period: str = Query("24h", description="Time period: 1h, 24h, 7d, 30d"),
    server_id: Optional[int] = Query(None, description="Filter by server ID"),
    db: Session = Depends(get_db)
):
    """Get latency history formatted for charts."""
    metrics = get_metrics(period=period, server_id=server_id, db=db)
    
    # Format for chart
    chart_data = []
    for metric in metrics:
        chart_data.append({
            "time": metric.timestamp.strftime("%H:%M"),
            "latency": metric.latency
        })
    
    # If no data, return simulated data
    if not chart_data:
        if period == "1h":
            hours = 1
        elif period == "24h":
            hours = 24
        elif period == "7d":
            hours = 168
        elif period == "30d":
            hours = 720
        else:
            hours = 24
        chart_data = data_generator.generate_historical_latency(hours)
    
    return chart_data


@router.get("/traffic-distribution")
def get_traffic_distribution():
    """Get traffic distribution data."""
    return data_generator.generate_traffic_distribution()


@router.get("/servers/{server_id}/status")
def get_server_status(server_id: int, db: Session = Depends(get_db)):
    """Get detailed server status with latest metrics."""
    server = db.query(Server).filter(Server.id == server_id).first()
    if not server:
        raise HTTPException(status_code=404, detail="Server not found")
    
    # Get latest metric
    latest_metric = db.query(Metric).filter(
        Metric.server_id == server_id
    ).order_by(desc(Metric.timestamp)).first()
    
    # Get uptime (simplified)
    from app.services.server_service import ServerService
    server_service = ServerService(use_real_monitoring=True)
    uptime = server_service.get_uptime()
    
    if latest_metric:
        return {
            "id": server.id,
            "name": server.name,
            "ip": server.ip_address,
            "status": server.status,
            "cpu": latest_metric.cpu_usage,
            "memory": latest_metric.memory_usage,
            "uptime": f"{uptime}%"
        }
    else:
        # Return default values if no metrics
        return {
            "id": server.id,
            "name": server.name,
            "ip": server.ip_address,
            "status": server.status,
            "cpu": 0.0,
            "memory": 0.0,
            "uptime": f"{uptime}%"
        }
