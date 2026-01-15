"""Alert model."""
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from app.database import Base


class AlertType(str, enum.Enum):
    """Alert type enum."""
    CRITICAL = "critical"
    WARNING = "warning"
    INFO = "info"


class Alert(Base):
    """Alert model."""
    __tablename__ = "alerts"
    
    id = Column(Integer, primary_key=True, index=True)
    server_id = Column(Integer, ForeignKey("servers.id"), nullable=True, index=True)
    type = Column(String, nullable=False, index=True)
    message = Column(String, nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    resolved = Column(Boolean, default=False, index=True)
    
    # Relationships
    server = relationship("Server", back_populates="alerts")
