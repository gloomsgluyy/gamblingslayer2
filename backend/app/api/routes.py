"""
API Routes - WITH REAL GESE INTEGRATION (FIXED)
"""

from fastapi import APIRouter, HTTPException, Query, Body, BackgroundTasks
from pydantic import BaseModel, Field, HttpUrl
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum

# 🔧 FIX: Correct import path!
try:
    from app.services.gese_integration import (
        GESE_AVAILABLE,
        run_gese_scan_async,
        get_scan_status,
        get_all_detections,
        get_detection_by_id,
        get_detection_stats
    )
    print("✅ GESE Integration loaded")
except ImportError as e:
    GESE_AVAILABLE = False
    print(f"⚠️ GESE Integration not available: {e}")

router = APIRouter()

# Pydantic Models
class ClassificationType(str, Enum):
    DIRECT_JUDOL = "DIRECT_JUDOL"
    DEFACE_FORWARD = "DEFACE_FORWARD"
    FALSE_POSITIVE = "FALSE_POSITIVE"
    SUSPECTED = "SUSPECTED"

class ScanRequest(BaseModel):
    keywords: Optional[List[str]] = Field(None, description="Keywords to search")
    max_results: int = Field(10, ge=1, le=50, description="Max results per keyword")
    headless: bool = Field(True, description="Run browser in headless mode")

# ============================================================================
# GESE ENDPOINTS - WITH REAL DETECTION
# ============================================================================

@router.post("/gese/scan", tags=["GESE Scanner"])
async def trigger_gese_scan(
    scan_request: ScanRequest,
    background_tasks: BackgroundTasks
):
    """
    🎯 **Trigger REAL GESE Detection Scan**
    
    This will actually run the detection engine!
    """
    
    # Check if GESE available
    if not GESE_AVAILABLE:
        raise HTTPException(
            status_code=503,
            detail="GESE Engine not available. Please check backend logs."
        )
    
    # Generate scan ID
    scan_id = f"scan_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    
    # Get keywords
    keywords = scan_request.keywords
    if not keywords:
        import os
        keywords_str = os.getenv("SEARCH_KEYWORDS", "gacor77,slot88,wd88")
        keywords = [k.strip() for k in keywords_str.split(",") if k.strip()]
    
    if not keywords:
        raise HTTPException(status_code=400, detail="No keywords provided")
    
    # Start scan in background
    background_tasks.add_task(
        run_gese_scan_async,
        scan_id,
        keywords,
        scan_request.max_results
    )
    
    # Calculate estimated time
    estimated_minutes = len(keywords) * 2
    
    return {
        "scan_id": scan_id,
        "status": "queued",
        "keywords": keywords,
        "max_results_per_keyword": scan_request.max_results,
        "headless_mode": scan_request.headless,
        "estimated_completion": (datetime.now()).isoformat(),
        "check_status_url": f"/api/gese/scan/{scan_id}",
        "message": "🚀 Real GESE scan started! Check status for progress."
    }

@router.get("/gese/scan/{scan_id}", tags=["GESE Scanner"])
async def get_gese_scan_status(scan_id: str):
    """
    📊 **Get Real Scan Status**
    """
    
    if not GESE_AVAILABLE:
        raise HTTPException(
            status_code=503,
            detail="GESE Engine not available"
        )
    
    # Get scan status
    status = get_scan_status(scan_id)
    
    if not status:
        raise HTTPException(
            status_code=404,
            detail=f"Scan {scan_id} not found"
        )
    
    return status

@router.get("/gese/detections", tags=["GESE Detections"])
async def get_detections(
    classification: Optional[ClassificationType] = Query(None),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0)
):
    """
    🔍 **Get Real Detection Results**
    """
    
    if not GESE_AVAILABLE:
        # Fallback to mock data
        return _get_mock_detections(classification, limit, offset)
    
    # Get real detections
    result = get_all_detections(
        limit=limit,
        offset=offset,
        classification=classification.value if classification else None
    )
    
    return result

@router.get("/gese/detections/{detection_id}", tags=["GESE Detections"])
async def get_detection_details(detection_id: str):
    """
    📄 **Get Detection Details**
    """
    
    if not GESE_AVAILABLE:
        # Fallback to mock
        return _get_mock_detection_details(detection_id)
    
    # Get real detection
    detection = get_detection_by_id(detection_id)
    
    if not detection:
        raise HTTPException(
            status_code=404,
            detail=f"Detection {detection_id} not found"
        )
    
    return detection

@router.get("/stats", tags=["Statistics"])
async def get_statistics():
    """
    📊 **Get Real Statistics**
    """
    print("🔍 /stats endpoint called")
    
    if not GESE_AVAILABLE:
        print("⚠️ GESE not available, returning mock stats")
        return _get_mock_stats()
    
    print("✅ GESE available, getting real stats")
    # Get real stats
    stats = get_detection_stats()
    print(f"📊 Returning stats: {stats}")
    return stats

# ============================================================================
# MOCK DATA FALLBACKS (when GESE not available)
# ============================================================================

def _get_mock_detections(classification, limit, offset):
    """Mock detections for fallback"""
    mock_detections = []
    for i in range(1, limit + 1):
        classification_type = ClassificationType.DIRECT_JUDOL if i % 3 != 0 else ClassificationType.DEFACE_FORWARD
        
        if classification and classification_type != classification:
            continue
        
        mock_detections.append({
            "id": f"det_{i + offset}",
            "classification": classification_type,
            "title": f"GACOR77 Slot Online {i}",
            "url": f"https://gacor77-{i}.com",
            "real_judol_urls": [f"https://gacor77-real-{i}.com"],
            "unique_domains": [f"gacor77-{i}.com"],
            "confidence_score": 85 + (i % 15),
            "mismatch_detected": classification_type == ClassificationType.DEFACE_FORWARD,
            "domain_type": "TRUSTED" if classification_type == ClassificationType.DEFACE_FORWARD else "COMMERCIAL",
            "detected_at": datetime.now().isoformat()
        })
    
    return {
        "total": len(mock_detections),
        "limit": limit,
        "offset": offset,
        "detections": mock_detections
    }

def _get_mock_detection_details(detection_id):
    """Mock detection details"""
    return {
        "id": detection_id,
        "classification": "DIRECT_JUDOL",
        "title": "GACOR77 - Situs Slot Online Terpercaya",
        "url": "https://gacor77.com",
        "real_judol_urls": ["https://gacor77.com/login"],
        "confidence_score": 95,
        "detected_at": datetime.now().isoformat(),
        "mismatch_info": {
            "is_mismatch": False,
            "domain_type": "COMMERCIAL"
        }
    }

def _get_mock_stats():
    """Mock statistics"""
    return {
        "timestamp": datetime.now().isoformat(),
        "total_sites_scanned": 0,
        "confirmed_judol": 0,
        "direct_judol": 0,
        "deface_forward": 0,
        "suspected": 0,  # Added suspected field
        "scan_status": "idle - using mock data"
    }

# Export router
__all__ = ["router"]