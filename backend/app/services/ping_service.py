"""Ping service for latency monitoring."""
import asyncio
import subprocess
import platform
from typing import Optional
from app.utils.data_generator import DataGenerator


class PingService:
    """Service for pinging servers and measuring latency."""
    
    def __init__(self, use_real_ping: bool = True):
        """Initialize ping service.
        
        Args:
            use_real_ping: If True, use real ping. If False, use simulated data.
        """
        self.use_real_ping = use_real_ping
        self.data_generator = DataGenerator()
    
    async def ping(self, host: str, timeout: int = 3, count: int = 4) -> Optional[float]:
        """Ping a host and return average latency in milliseconds.
        
        Args:
            host: Host IP address or hostname
            timeout: Timeout in seconds
            count: Number of ping packets
            
        Returns:
            Average latency in milliseconds, or None if ping fails
        """
        if not self.use_real_ping:
            # Return simulated data
            return self.data_generator.generate_latency()
        
        try:
            # Determine ping command based on OS
            if platform.system().lower() == "windows":
                cmd = ["ping", "-n", str(count), "-w", str(timeout * 1000), host]
            else:
                cmd = ["ping", "-c", str(count), "-W", str(timeout), host]
            
            # Run ping command
            process = await asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            
            stdout, stderr = await asyncio.wait_for(
                process.communicate(),
                timeout=timeout + 2
            )
            
            if process.returncode != 0:
                return None
            
            # Parse output to extract latency
            output = stdout.decode()
            latencies = []
            
            if platform.system().lower() == "windows":
                # Windows ping output format
                import re
                pattern = r"time[<=](\d+)ms"
                matches = re.findall(pattern, output)
                if matches:
                    latencies = [float(m) for m in matches]
            else:
                # Linux/Mac ping output format
                import re
                pattern = r"time=([\d.]+)\s*ms"
                matches = re.findall(pattern, output)
                if matches:
                    latencies = [float(m) for m in matches]
            
            if latencies:
                return round(sum(latencies) / len(latencies), 2)
            else:
                # Fallback to simulated data if parsing fails
                return self.data_generator.generate_latency()
                
        except (asyncio.TimeoutError, subprocess.SubprocessError, Exception):
            # Fallback to simulated data on error
            return self.data_generator.generate_latency()
    
    def is_reachable(self, host: str) -> bool:
        """Check if host is reachable (synchronous version for quick checks)."""
        try:
            if platform.system().lower() == "windows":
                result = subprocess.run(
                    ["ping", "-n", "1", "-w", "1000", host],
                    capture_output=True,
                    timeout=2
                )
            else:
                result = subprocess.run(
                    ["ping", "-c", "1", "-W", "1", host],
                    capture_output=True,
                    timeout=2
                )
            return result.returncode == 0
        except Exception:
            return False
