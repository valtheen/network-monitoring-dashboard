"""Main monitoring service that orchestrates all monitoring."""
import asyncio
from typing import Dict, List
from datetime import datetime
from sqlalchemy.orm import Session
from app.models.server import Server
from app.models.metric import Metric
from app.models.alert import Alert
from app.services.ping_service import PingService
from app.services.bandwidth_service import BandwidthService
from app.services.server_service import ServerService
from app.services.alert_service import AlertService
from app.config import settings


class MonitorService:
    """Main service for orchestrating network monitoring."""
    
    def __init__(self, db: Session, use_real_monitoring: bool = True):
        """Initialize monitor service.
        
        Args:
            db: Database session
            use_real_monitoring: Whether to use real monitoring or simulated data
        """
        self.db = db
        self.ping_service = PingService(use_real_ping=use_real_monitoring)
        self.bandwidth_service = BandwidthService(use_real_monitoring=use_real_monitoring)
        self.server_service = ServerService(use_real_monitoring=use_real_monitoring)
        self.alert_service = AlertService(db)
        self.running = False
    
    async def monitor_server(self, server: Server) -> Dict:
        """Monitor a single server.
        
        Args:
            server: Server to monitor
            
        Returns:
            Dictionary with monitoring results
        """
        # Check if server is reachable
        is_reachable = self.ping_service.is_reachable(server.ip_address)
        
        if is_reachable:
            server.status = "online"
        else:
            server.status = "offline"
        
        # Get latency
        latency = await self.ping_service.ping(
            server.ip_address,
            timeout=settings.ping_timeout,
            count=settings.ping_count
        )
        
        # Get bandwidth (for local server monitoring)
        bandwidth = self.bandwidth_service.get_bandwidth()
        
        # Get server metrics
        server_metrics = self.server_service.get_server_metrics()
        
        # Create metric record
        metric = Metric(
            server_id=server.id,
            bandwidth_upload=bandwidth["upload"],
            bandwidth_download=bandwidth["download"],
            latency=latency or 0.0,
            cpu_usage=server_metrics["cpu"],
            memory_usage=server_metrics["memory"]
        )
        
        self.db.add(metric)
        
        # Check for alerts
        self.alert_service.check_and_create_alert(
            server,
            server_metrics["cpu"],
            server_metrics["memory"],
            latency
        )
        
        # Update server status based on metrics
        if server_metrics["cpu"] >= settings.cpu_warning_threshold or \
           server_metrics["memory"] >= settings.memory_warning_threshold:
            server.status = "warning"
        elif is_reachable:
            server.status = "online"
        else:
            server.status = "offline"
        
        self.db.commit()
        self.db.refresh(server)
        
        return {
            "server_id": server.id,
            "status": server.status,
            "bandwidth": bandwidth,
            "latency": latency,
            "cpu": server_metrics["cpu"],
            "memory": server_metrics["memory"],
            "uptime": server_metrics["uptime"]
        }
    
    async def monitor_all_servers(self) -> List[Dict]:
        """Monitor all servers.
        
        Returns:
            List of monitoring results for all servers
        """
        servers = self.db.query(Server).all()
        
        if not servers:
            return []
        
        # Monitor all servers concurrently
        tasks = [self.monitor_server(server) for server in servers]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Filter out exceptions
        return [r for r in results if isinstance(r, dict)]
    
    async def start_continuous_monitoring(self):
        """Start continuous monitoring loop."""
        self.running = True
        
        while self.running:
            try:
                await self.monitor_all_servers()
                await asyncio.sleep(settings.monitoring_interval)
            except Exception as e:
                print(f"Error in monitoring loop: {e}")
                await asyncio.sleep(settings.monitoring_interval)
    
    def stop_monitoring(self):
        """Stop continuous monitoring."""
        self.running = False
