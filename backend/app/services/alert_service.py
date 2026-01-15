"""Alert generation service."""
from typing import List, Dict, Optional
from datetime import datetime
from sqlalchemy.orm import Session
from app.models.alert import Alert, AlertType
from app.models.server import Server
from app.config import settings


class AlertService:
    """Service for generating and managing alerts."""
    
    def __init__(self, db: Session):
        """Initialize alert service.
        
        Args:
            db: Database session
        """
        self.db = db
    
    def check_and_create_alert(
        self,
        server: Server,
        cpu_usage: float,
        memory_usage: float,
        latency: Optional[float]
    ) -> Optional[Alert]:
        """Check metrics and create alert if thresholds are exceeded.
        
        Args:
            server: Server object
            cpu_usage: CPU usage percentage
            memory_usage: Memory usage percentage
            latency: Latency in milliseconds
            
        Returns:
            Created Alert object or None
        """
        alert = None
        
        # Check CPU usage
        if cpu_usage >= settings.cpu_critical_threshold:
            alert = self._create_alert(
                server,
                AlertType.CRITICAL,
                f"{server.name} CPU usage is {cpu_usage}% (critical threshold: {settings.cpu_critical_threshold}%)"
            )
        elif cpu_usage >= settings.cpu_warning_threshold:
            alert = self._create_alert(
                server,
                AlertType.WARNING,
                f"{server.name} CPU usage is {cpu_usage}% (warning threshold: {settings.cpu_warning_threshold}%)"
            )
        
        # Check memory usage
        if memory_usage >= settings.memory_critical_threshold:
            alert = self._create_alert(
                server,
                AlertType.CRITICAL,
                f"{server.name} Memory usage is {memory_usage}% (critical threshold: {settings.memory_critical_threshold}%)"
            )
        elif memory_usage >= settings.memory_warning_threshold and not alert:
            alert = self._create_alert(
                server,
                AlertType.WARNING,
                f"{server.name} Memory usage is {memory_usage}% (warning threshold: {settings.memory_warning_threshold}%)"
            )
        
        # Check latency
        if latency and latency >= settings.latency_critical_threshold:
            alert = self._create_alert(
                server,
                AlertType.CRITICAL,
                f"{server.name} Latency is {latency}ms (critical threshold: {settings.latency_critical_threshold}ms)"
            )
        elif latency and latency >= settings.latency_warning_threshold and not alert:
            alert = self._create_alert(
                server,
                AlertType.WARNING,
                f"{server.name} Latency is {latency}ms (warning threshold: {settings.latency_warning_threshold}ms)"
            )
        
        # Check if server is offline
        if server.status == "offline":
            alert = self._create_alert(
                server,
                AlertType.CRITICAL,
                f"{server.name} is offline"
            )
        
        return alert
    
    def _create_alert(
        self,
        server: Server,
        alert_type: AlertType,
        message: str
    ) -> Alert:
        """Create a new alert.
        
        Args:
            server: Server object
            alert_type: Type of alert
            message: Alert message
            
        Returns:
            Created Alert object
        """
        # Check if similar alert already exists and is not resolved
        existing = self.db.query(Alert).filter(
            Alert.server_id == server.id,
            Alert.message == message,
            Alert.resolved == False
        ).first()
        
        if existing:
            return existing
        
        alert = Alert(
            server_id=server.id,
            type=alert_type.value,
            message=message,
            resolved=False
        )
        
        self.db.add(alert)
        self.db.commit()
        self.db.refresh(alert)
        
        return alert
    
    def get_recent_alerts(self, limit: int = 10) -> List[Alert]:
        """Get recent alerts.
        
        Args:
            limit: Maximum number of alerts to return
            
        Returns:
            List of recent alerts
        """
        return self.db.query(Alert).filter(
            Alert.resolved == False
        ).order_by(Alert.timestamp.desc()).limit(limit).all()
