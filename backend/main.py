"""
FastAPI Main Application - Gambling Slayer GESE + NERE
Entry point for the autonomous threat intelligence platform
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import uvicorn
from datetime import datetime
import os
from dotenv import load_dotenv

# Import routers
from app.api.routes import router as api_router
from app.api.nere_routes import router as nere_router

# Load environment variables
load_dotenv()

# Lifespan context manager for startup/shutdown events
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan events for the application
    Startup: Initialize database, start background workers
    Shutdown: Close connections, cleanup
    """
    # Startup
    print("🚀 Starting Gambling Slayer API...")
    print(f"   Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"   Debug Mode: {os.getenv('DEBUG', 'False')}")
    print("   Modules: GESE ✓ | NERE ✓")
    
    yield
    
    # Shutdown
    print("👋 Shutting down Gambling Slayer API...")

# Create FastAPI app
app = FastAPI(
    title="Gambling Slayer - Threat Intelligence Platform",
    description="""
    🎯 **Autonomous Threat Intelligence & Disruption Platform**
    
    ## Modules
    
    ### 🔍 GESE (Gambling Ecosystem Search Engine)
    - Multi-layer detection with 4-stage pipeline
    - Domain-content mismatch identification
    - Real URL extraction via button clicking
    - 24/7 autonomous scanning
    
    ### 📢 NERE (Network Evidence Reporting Engine)
    - Public reporting interface (#BERANTAS JUDOL)
    - Community-powered threat intelligence
    - Platform-specific reporting (Instagram, TikTok, etc.)
    - Verification and moderation system
    
    ### 📊 Additional Modules
    - CME: Counter Mobility Engine
    - SIR: Shadow Infrastructure Radar
    - FCEM: Financial Channel Exposure
    - And more...
    
    ## Detection Layers (GESE)
    
    1. **Layer 1**: Google scraping (keyword-based)
    2. **Layer 2**: Smart scan (keyword scoring + mismatch detection)
    3. **Layer 3**: Real URL extraction (button clicking)
    4. **Layer 4**: Infrastructure fingerprinting
    
    ## Classification Types
    
    * 🔴 **DIRECT_JUDOL**: Pure gambling site
    * ⚠️ **DEFACE_FORWARD**: Compromised trusted domain forwarding to judol
    * 🟡 **SUSPECTED**: Suspicious but unconfirmed
    * ⚪ **FALSE_POSITIVE**: Low confidence detection
    
    ## API Documentation
    
    - Interactive docs: `/docs`
    - Alternative docs: `/redoc`
    - Health check: `/health`
    """,
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# CORS middleware - Allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # React dev server
        "http://localhost:5173",  # Vite dev server
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173",
        "http://localhost:5174",  
        "http://127.0.0.1:5174",
        # Add production URLs here when deploying
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================================
# REGISTER ROUTERS
# ============================================================================

# GESE Module Routes (existing)
# ✅ FIX: Add /api prefix for GESE routes
app.include_router(api_router, prefix="/api")

# NERE Module Routes (new)
# Already has /api/nere prefix in nere_routes.py
app.include_router(nere_router)

# ============================================================================
# ROOT & HEALTH ENDPOINTS
# ============================================================================

@app.get("/", tags=["Root"])
async def root():
    """
    Root endpoint - API health check
    """
    return {
        "name": "Gambling Slayer - Threat Intelligence Platform",
        "version": "1.0.0",
        "status": "online",
        "timestamp": datetime.now().isoformat(),
        "modules": {
            "gese": "✓ Gambling Ecosystem Search Engine",
            "nere": "✓ Network Evidence Reporting Engine",
            "cme": "⏳ Counter Mobility Engine",
            "sir": "⏳ Shadow Infrastructure Radar",
            "fcem": "⏳ Financial Channel Exposure"
        },
        "endpoints": {
            "docs": "/docs",
            "health": "/health",
            "gese_stats": "/api/stats",
            "nere_public": "/api/nere/stats",
            "nere_admin": "/api/nere/admin/reports"
        }
    }

@app.get("/health", tags=["Health"])
async def health_check():
    """
    Health check endpoint for monitoring
    Returns system status and statistics
    """
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "uptime": "N/A",
        "services": {
            "api": "online",
            "gese_engine": "ready",
            "nere_storage": "ready",
            "database": "in-memory",  # Changed from pending
            "workers": "pending"
        },
        "modules": {
            "gese": "operational",
            "nere": "operational"
        }
    }

@app.get("/api/info", tags=["Info"])
async def api_info():
    """
    Get API configuration and capabilities
    """
    return {
        "api_name": "Gambling Slayer",
        "version": "1.0.0",
        "debug_mode": os.getenv("DEBUG", "False") == "True",
        "features": {
            "gese_detection": True,
            "nere_reporting": True,
            "nere_admin": True,
            "dashboard": True,
            "real_time_scanning": True,
            "autonomous_mode": False,
            "public_portal": True
        },
        "modules": {
            "gese": {
                "status": "active",
                "description": "Gambling Ecosystem Search Engine",
                "endpoints": [
                    "/api/gese/scan",
                    "/api/gese/detections",
                    "/api/stats"
                ]
            },
            "nere": {
                "status": "active",
                "description": "Network Evidence Reporting Engine",
                "public_endpoints": [
                    "/api/nere/report",
                    "/api/nere/stats",
                    "/api/nere/recent"
                ],
                "admin_endpoints": [
                    "/api/nere/admin/reports",
                    "/api/nere/admin/reports/{id}/verify"
                ]
            }
        },
        "detection_config": {
            "scrape_interval_minutes": int(os.getenv("SCRAPE_INTERVAL_MINUTES", "30")),
            "max_results_per_keyword": int(os.getenv("MAX_RESULTS_PER_KEYWORD", "10")),
            "confidence_thresholds": {
                "level_2": 30,
                "level_3": 50
            }
        }
    }

# ============================================================================
# EXCEPTION HANDLERS
# ============================================================================

@app.exception_handler(404)
async def not_found_handler(request, exc):
    return JSONResponse(
        status_code=404,
        content={
            "error": "Not Found",
            "message": "The requested resource was not found",
            "path": str(request.url),
            "suggestion": "Check /docs for available endpoints"
        }
    )

@app.exception_handler(500)
async def internal_error_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal Server Error",
            "message": "An unexpected error occurred",
            "suggestion": "Please try again later or contact support"
        }
    )

# ============================================================================
# RUN APPLICATION
# ============================================================================

if __name__ == "__main__":
    # Get host and port from environment or use defaults
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "8000"))
    debug = os.getenv("DEBUG", "True") == "True"
    
    print("="*70)
    print("🚀 GAMBLING SLAYER - THREAT INTELLIGENCE PLATFORM")
    print("="*70)
    print(f"   Host: {host}")
    print(f"   Port: {port}")
    print(f"   Debug: {debug}")
    print(f"")
    print(f"   📊 Dashboard: http://{host}:{port}/")
    print(f"   📖 API Docs: http://{host}:{port}/docs")
    print(f"")
    print(f"   Modules:")
    print(f"   ✓ GESE (Gambling Ecosystem Search Engine)")
    print(f"   ✓ NERE (Network Evidence Reporting)")
    print(f"")
    print(f"   Key Endpoints:")
    print(f"   • GESE Stats: /api/stats")
    print(f"   • NERE Public: /api/nere/stats")
    print(f"   • NERE Admin: /api/nere/admin/reports")
    print("="*70)
    
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=debug,
        log_level="info"
    )