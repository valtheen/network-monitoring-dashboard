"""FastAPI application entry point."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import asyncio
from sqlalchemy.orm import Session

from app.config import settings
from app.database import init_db, get_db, SessionLocal
from app.api import routes, websocket
from app.services.monitor_service import MonitorService


# Global monitor service
monitor_service: MonitorService = None
monitoring_task = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup and shutdown."""
    # Startup
    print("Initializing database...")
    init_db()
    
    # Create default servers if none exist
    db = SessionLocal()
    try:
        from app.models.server import Server
        servers = db.query(Server).all()
        if not servers:
            # Add some default servers for demo
            default_servers = [
                Server(name="Web Server 1", ip_address="192.168.1.10", status="offline"),
                Server(name="Database Server", ip_address="192.168.1.20", status="offline"),
                Server(name="API Server", ip_address="192.168.1.30", status="offline"),
                Server(name="Storage Server", ip_address="192.168.1.40", status="offline"),
                Server(name="Mail Server", ip_address="192.168.1.50", status="offline"),
            ]
            for server in default_servers:
                db.add(server)
            db.commit()
            print("Created default servers for demo")
    finally:
        db.close()
    
    # Initialize monitor service
    global monitor_service, monitoring_task
    db = SessionLocal()
    try:
        # Use hybrid monitoring (real + simulated fallback)
        monitor_service = MonitorService(db, use_real_monitoring=True)
        websocket.manager.set_monitor_service(monitor_service)
        
        # Start background monitoring task
        monitoring_task = asyncio.create_task(
            websocket.manager.start_monitoring(db)
        )
        print("Started background monitoring service")
    except Exception as e:
        print(f"Error starting monitor service: {e}")
    
    yield
    
    # Shutdown
    print("Shutting down...")
    if monitor_service:
        monitor_service.stop_monitoring()
    if monitoring_task:
        monitoring_task.cancel()
        try:
            await monitoring_task
        except asyncio.CancelledError:
            pass
    print("Shutdown complete")


# Create FastAPI app
app = FastAPI(
    title="Network Monitoring Dashboard API",
    description="API for network monitoring dashboard",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(routes.router)
app.include_router(websocket.router)


@app.get("/")
def root():
    """Root endpoint."""
    return {
        "message": "Network Monitoring Dashboard API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}
