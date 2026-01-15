"""Simulated data generator for testing and fallback."""
import random
from datetime import datetime, timedelta
from typing import Dict, List


class DataGenerator:
    """Generate simulated network monitoring data."""
    
    @staticmethod
    def generate_bandwidth() -> Dict[str, float]:
        """Generate simulated bandwidth data."""
        base_upload = random.uniform(30, 90)
        base_download = random.uniform(50, 100)
        
        # Add some variation
        upload = max(0, base_upload + random.uniform(-10, 10))
        download = max(0, base_download + random.uniform(-10, 10))
        
        return {
            "upload": round(upload, 2),
            "download": round(download, 2)
        }
    
    @staticmethod
    def generate_latency() -> float:
        """Generate simulated latency data."""
        base_latency = random.uniform(8, 30)
        return round(base_latency, 2)
    
    @staticmethod
    def generate_server_metrics() -> Dict[str, float]:
        """Generate simulated server metrics."""
        cpu = random.uniform(20, 95)
        memory = random.uniform(30, 90)
        
        return {
            "cpu": round(cpu, 2),
            "memory": round(memory, 2)
        }
    
    @staticmethod
    def generate_historical_bandwidth(hours: int = 24) -> List[Dict]:
        """Generate historical bandwidth data."""
        data = []
        now = datetime.now()
        
        for i in range(hours):
            timestamp = now - timedelta(hours=hours - i)
            bandwidth = DataGenerator.generate_bandwidth()
            data.append({
                "time": timestamp.strftime("%H:%M"),
                "upload": bandwidth["upload"],
                "download": bandwidth["download"]
            })
        
        return data
    
    @staticmethod
    def generate_historical_latency(hours: int = 24) -> List[Dict]:
        """Generate historical latency data."""
        data = []
        now = datetime.now()
        
        for i in range(hours):
            timestamp = now - timedelta(hours=hours - i)
            latency = DataGenerator.generate_latency()
            data.append({
                "time": timestamp.strftime("%H:%M"),
                "latency": latency
            })
        
        return data
    
    @staticmethod
    def generate_traffic_distribution() -> List[Dict]:
        """Generate traffic distribution data."""
        categories = [
            {"name": "Web", "color": "#3b82f6"},
            {"name": "Streaming", "color": "#8b5cf6"},
            {"name": "Gaming", "color": "#ec4899"},
            {"name": "Downloads", "color": "#f59e0b"},
            {"name": "Others", "color": "#10b981"}
        ]
        
        # Generate random percentages that sum to 100
        values = [random.uniform(5, 40) for _ in categories]
        total = sum(values)
        values = [round((v / total) * 100, 1) for v in values]
        
        return [
            {**cat, "value": val}
            for cat, val in zip(categories, values)
        ]
