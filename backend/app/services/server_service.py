"""Server monitoring service."""
import psutil
import time
from typing import Dict, Optional
from datetime import datetime
from app.utils.data_generator import DataGenerator


class ServerService:
    """Service for monitoring server resources."""
    
    def __init__(self, use_real_monitoring: bool = True):
        """Initialize server service.
        
        Args:
            use_real_monitoring: If True, use real monitoring. If False, use simulated data.
        """
        self.use_real_monitoring = use_real_monitoring
        self.data_generator = DataGenerator()
        self.boot_time = psutil.boot_time() if use_real_monitoring else time.time()
    
    def get_cpu_usage(self) -> float:
        """Get current CPU usage percentage.
        
        Returns:
            CPU usage percentage (0-100)
        """
        if not self.use_real_monitoring:
            return self.data_generator.generate_server_metrics()["cpu"]
        
        try:
            return round(psutil.cpu_percent(interval=1), 2)
        except Exception:
            return self.data_generator.generate_server_metrics()["cpu"]
    
    def get_memory_usage(self) -> float:
        """Get current memory usage percentage.
        
        Returns:
            Memory usage percentage (0-100)
        """
        if not self.use_real_monitoring:
            return self.data_generator.generate_server_metrics()["memory"]
        
        try:
            memory = psutil.virtual_memory()
            return round(memory.percent, 2)
        except Exception:
            return self.data_generator.generate_server_metrics()["memory"]
    
    def get_uptime(self) -> float:
        """Get system uptime percentage (simplified - always high for demo).
        
        Returns:
            Uptime percentage
        """
        if not self.use_real_monitoring:
            return 99.5
        
        try:
            uptime_seconds = time.time() - self.boot_time
            # For demo purposes, calculate uptime as percentage
            # In real scenario, this would be based on actual uptime tracking
            return round(99.0 + (uptime_seconds % 100) / 100, 1)
        except Exception:
            return 99.5
    
    def get_server_metrics(self) -> Dict[str, float]:
        """Get all server metrics.
        
        Returns:
            Dictionary with cpu, memory, and uptime
        """
        return {
            "cpu": self.get_cpu_usage(),
            "memory": self.get_memory_usage(),
            "uptime": self.get_uptime()
        }
