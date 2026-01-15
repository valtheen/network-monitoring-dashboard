"""Configuration settings for the application."""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings."""
    
    # Database
    database_url: str = "sqlite:///./network_monitor.db"
    
    # Monitoring
    monitoring_interval: int = 10  # seconds
    ping_timeout: int = 3  # seconds
    ping_count: int = 4
    
    # Alert thresholds
    cpu_warning_threshold: float = 70.0
    cpu_critical_threshold: float = 90.0
    memory_warning_threshold: float = 70.0
    memory_critical_threshold: float = 90.0
    latency_warning_threshold: float = 50.0  # ms
    latency_critical_threshold: float = 100.0  # ms
    
    # Server
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    cors_origins: list[str] = ["http://localhost:5173", "http://localhost:3000"]
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
