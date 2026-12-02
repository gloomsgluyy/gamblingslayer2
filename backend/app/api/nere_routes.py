"""
NERE API Routes - Public & Admin Endpoints
Handles report submission, stats, verification, and moderation

✅ UPDATED: Now using NEREStorageDB (SQLite Database)
"""

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

# Import database storage (UPDATED)
from app.services.nere_storage_db import NEREStorageDB

router = APIRouter(prefix="/api/nere", tags=["NERE"])

# Initialize storage with database (UPDATED)
nere_storage = NEREStorageDB('nere_reports.db')

# ============================================================================
# REQUEST MODELS
# ============================================================================

class ReportSubmission(BaseModel):
    """Public report submission"""
    url: str = Field(..., description="URL or link being reported")
    platform: str = Field(..., description="Platform (instagram, tiktok, etc)")
    content_type: str = Field(..., description="Type of content (link, ad, post, etc)")
    username: Optional[str] = Field(None, description="Username or account name")
    description: str = Field(..., min_length=20, description="Description of the report")
    reporter_name: Optional[str] = Field("Anonymous User", description="Reporter name (optional)")
    reporter_email: Optional[str] = Field(None, description="Reporter email (optional)")
    evidence_urls: Optional[List[str]] = Field(default_factory=list, description="Evidence URLs")

class ReportVerification(BaseModel):
    """Admin verification action"""
    classification: str = Field(..., description="Classification (DIRECT_JUDOL, SUSPECTED, etc)")
    verified_by: Optional[str] = Field("Admin", description="Admin name")

class ReportRejection(BaseModel):
    """Admin rejection action"""
    reason: Optional[str] = Field(None, description="Rejection reason")

# ============================================================================
# PUBLIC ENDPOINTS
# ============================================================================

@router.post("/report", status_code=status.HTTP_201_CREATED)
async def submit_report(report: ReportSubmission):
    """
    PUBLIC: Submit a new report
    Used by NERE Public Portal
    """
    try:
        created_report = nere_storage.create_report(report.dict())
        
        return {
            "success": True,
            "message": "Laporan berhasil dikirim!",
            "report_id": created_report["report_id"],  # FIXED: use report_id not id
            "data": created_report
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to submit report: {str(e)}"
        )

@router.get("/stats")
async def get_public_stats():
    """
    PUBLIC: Get public statistics
    Used by NERE Public Portal for stats cards
    """
    try:
        stats = nere_storage.get_stats()
        
        return {
            "success": True,
            "data": stats
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch stats: {str(e)}"
        )

@router.get("/stats/platforms")
async def get_platform_breakdown():
    """
    PUBLIC: Get platform breakdown statistics
    Used for platform distribution chart
    """
    try:
        platforms = nere_storage.get_platform_stats()  # FIXED: method name
        
        return {
            "success": True,
            "data": platforms
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch platform stats: {str(e)}"
        )

@router.get("/stats/trend")
async def get_weekly_trend():
    """
    PUBLIC: Get 7-day report trend
    Used for trend chart
    """
    try:
        trend = nere_storage.get_trend_data(days=7)  # FIXED: method name & param
        
        return {
            "success": True,
            "data": trend
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch trend: {str(e)}"
        )

@router.get("/recent")
async def get_recent_reports(limit: int = 10):
    """
    PUBLIC: Get recent verified reports
    Used for live feed on public portal
    """
    try:
        reports = nere_storage.get_recent_reports(limit=limit)  # FIXED: method name
        
        return {
            "success": True,
            "data": reports
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch recent reports: {str(e)}"
        )

@router.get("/leaderboard")
async def get_leaderboard(limit: int = 10):
    """
    PUBLIC: Get top reporters leaderboard
    """
    try:
        leaderboard = nere_storage.get_leaderboard(limit=limit)  # FIXED: method name
        
        return {
            "success": True,
            "data": leaderboard
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch leaderboard: {str(e)}"
        )

# ============================================================================
# ADMIN ENDPOINTS
# ============================================================================

@router.get("/admin/reports")
async def get_all_reports_admin(
    status: Optional[str] = None,
    limit: int = 50
):
    """
    ADMIN: Get all reports with full details
    Used by admin dashboard to view and moderate reports
    
    Query params:
    - status: Filter by status (pending, verified, rejected)
    - limit: Max number of reports to return
    """
    try:
        result = nere_storage.get_reports(status=status, limit=limit)  # FIXED: returns dict with total & reports
        
        return {
            "success": True,
            "total": result["total"],
            "data": result["reports"]
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch reports: {str(e)}"
        )

@router.get("/admin/reports/{report_id}")
async def get_report_details(report_id: str):
    """
    ADMIN: Get detailed report information
    """
    report = nere_storage.get_report(report_id)
    
    if not report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Report {report_id} not found"
        )
    
    return {
        "success": True,
        "data": report
    }

@router.post("/admin/reports/{report_id}/verify")
async def verify_report(report_id: str, verification: ReportVerification):
    """
    ADMIN: Verify a report and set classification
    """
    try:
        report = nere_storage.verify_report(
            report_id=report_id,
            classification=verification.classification,
            verified_by=verification.verified_by
        )
        
        return {
            "success": True,
            "message": f"Report {report_id} verified successfully",
            "data": report
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to verify report: {str(e)}"
        )

@router.post("/admin/reports/{report_id}/reject")
async def reject_report(report_id: str, rejection: ReportRejection):
    """
    ADMIN: Reject a report
    """
    try:
        report = nere_storage.reject_report(
            report_id=report_id,
            reason=rejection.reason or "No reason provided"
        )
        
        return {
            "success": True,
            "message": f"Report {report_id} rejected",
            "data": report
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to reject report: {str(e)}"
        )

@router.get("/admin/stats/detailed")
async def get_detailed_stats():
    """
    ADMIN: Get detailed statistics with breakdown
    """
    try:
        stats = nere_storage.get_stats()
        platforms = nere_storage.get_platform_stats()
        trend = nere_storage.get_trend_data(days=7)
        
        return {
            "success": True,
            "data": {
                "overview": {
                    "total_reports": stats["total_reports"],
                    "pending_verification": stats["pending_verification"],
                    "verified_judol": stats["verified_judol"],
                    "rejected": stats["rejected"]
                },
                "platforms": platforms,
                "trend": trend,
                "top_reporters": stats["top_reporters"],
                "recent_verified": stats["recent_verified"]
            }
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch detailed stats: {str(e)}"
        )

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def _relative_time(timestamp: str) -> str:
    """Convert ISO timestamp to relative time"""
    try:
        dt = datetime.fromisoformat(timestamp)
        now = datetime.now()
        diff = now - dt
        
        if diff.total_seconds() < 60:
            return "Baru saja"
        elif diff.total_seconds() < 3600:
            minutes = int(diff.total_seconds() / 60)
            return f"{minutes}m"
        elif diff.total_seconds() < 86400:
            hours = int(diff.total_seconds() / 3600)
            return f"{hours}h"
        else:
            days = int(diff.total_seconds() / 86400)
            return f"{days}d"
    except:
        return "Unknown"

# ============================================================================
# HEALTH CHECK
# ============================================================================

@router.get("/health")
async def health_check():
    """Check NERE system health"""
    try:
        stats = nere_storage.get_stats()
        return {
            "status": "healthy",
            "module": "NERE",
            "storage": "SQLite Database",
            "total_reports": stats["total_reports"],
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "module": "NERE",
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }