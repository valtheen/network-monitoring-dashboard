"""Metric model."""
from sqlalchemy import Column, Integer, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class Metric(Base):
    """Network metrics model."""
    __tablename__ = "metrics"
    
    id = Column(Integer, primary_key=True, index=True)
    server_id = Column(Integer, ForeignKey("servers.id"), nullable=False, index=True)
    timestamp = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    
    # Network metrics
    bandwidth_upload = Column(Float, default=0.0)  # Mbps
    bandwidth_download = Column(Float, default=0.0)  # Mbps
    latency = Column(Float, default=0.0)  # ms
    
    # Server metrics
    cpu_usage = Column(Float, default=0.0)  # percentage
    memory_usage = Column(Float, default=0.0)  # percentage
    
    # Relationships
    server = relationship("Server", back_populates="metrics")
