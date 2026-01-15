"""Bandwidth monitoring service."""
import psutil
import time
from typing import Dict, Optional
from app.utils.data_generator import DataGenerator


class BandwidthService:
    """Service for monitoring network bandwidth."""
    
    def __init__(self, use_real_monitoring: bool = True):
        """Initialize bandwidth service.
        
        Args:
            use_real_monitoring: If True, use real monitoring. If False, use simulated data.
        """
        self.use_real_monitoring = use_real_monitoring
        self.data_generator = DataGenerator()
        self.last_sent = 0
        self.last_recv = 0
        self.last_time = time.time()
    
    def get_bandwidth(self) -> Dict[str, float]:
        """Get current bandwidth usage.
        
        Returns:
            Dictionary with 'upload' and 'download' in Mbps
        """
        if not self.use_real_monitoring:
            return self.data_generator.generate_bandwidth()
        
        try:
            # Get network I/O stats
            net_io = psutil.net_io_counters()
            current_time = time.time()
            
            # Calculate bytes per second
            if self.last_time > 0:
                time_diff = current_time - self.last_time
                if time_diff > 0:
                    sent_speed = (net_io.bytes_sent - self.last_sent) / time_diff
                    recv_speed = (net_io.bytes_recv - self.last_recv) / time_diff
                    
                    # Convert to Mbps (bytes to bits, then to megabits)
                    upload_mbps = (sent_speed * 8) / (1024 * 1024)
                    download_mbps = (recv_speed * 8) / (1024 * 1024)
                else:
                    upload_mbps = 0.0
                    download_mbps = 0.0
            else:
                upload_mbps = 0.0
                download_mbps = 0.0
            
            # Update last values
            self.last_sent = net_io.bytes_sent
            self.last_recv = net_io.bytes_recv
            self.last_time = current_time
            
            return {
                "upload": round(max(0, upload_mbps), 2),
                "download": round(max(0, download_mbps), 2)
            }
        except Exception:
            # Fallback to simulated data on error
            return self.data_generator.generate_bandwidth()
