"""
NERE Storage Layer - In-Memory Storage
Handles report storage, stats calculation, and data retrieval
"""

from datetime import datetime, timedelta
from typing import List, Dict, Optional
from collections import defaultdict
import uuid

class NEREStorage:
    """In-memory storage for NERE reports"""
    
    def __init__(self):
        self.reports: Dict[str, Dict] = {}
        self.report_counter = 0
        self.leaderboard: Dict[str, int] = defaultdict(int)
    
    def create_report(self, report_data: Dict) -> Dict:
        """Create a new report"""
        self.report_counter += 1
        report_id = f"NERE-{self.report_counter:06d}"
        
        report = {
            "id": report_id,
            "url": report_data.get("url"),
            "platform": report_data.get("platform"),
            "content_type": report_data.get("content_type"),
            "username": report_data.get("username", "Anonymous"),
            "description": report_data.get("description"),
            "reporter_name": report_data.get("reporter_name", "Anonymous User"),
            "status": "pending",  # pending, verified, rejected
            "classification": None,  # Will be set after verification
            "created_at": datetime.now().isoformat(),
            "verified_at": None,
            "verified_by": None,
            "evidence_urls": report_data.get("evidence_urls", [])
        }
        
        self.reports[report_id] = report
        
        # Update leaderboard
        reporter = report["reporter_name"]
        self.leaderboard[reporter] += 1
        
        return report
    
    def get_report(self, report_id: str) -> Optional[Dict]:
        """Get a single report by ID"""
        return self.reports.get(report_id)
    
    def get_all_reports(self, status: Optional[str] = None, limit: int = 50) -> List[Dict]:
        """Get all reports, optionally filtered by status"""
        reports = list(self.reports.values())
        
        if status:
            reports = [r for r in reports if r["status"] == status]
        
        # Sort by created_at descending
        reports.sort(key=lambda x: x["created_at"], reverse=True)
        
        return reports[:limit]
    
    def verify_report(self, report_id: str, classification: str, verified_by: str = "Admin") -> Optional[Dict]:
        """Verify a report and set classification"""
        report = self.reports.get(report_id)
        
        if not report:
            return None
        
        report["status"] = "verified"
        report["classification"] = classification
        report["verified_at"] = datetime.now().isoformat()
        report["verified_by"] = verified_by
        
        return report
    
    def reject_report(self, report_id: str, reason: str = None) -> Optional[Dict]:
        """Reject a report"""
        report = self.reports.get(report_id)
        
        if not report:
            return None
        
        report["status"] = "rejected"
        report["rejection_reason"] = reason
        
        return report
    
    def get_stats(self) -> Dict:
        """Calculate overall statistics"""
        total_reports = len(self.reports)
        verified = len([r for r in self.reports.values() if r["status"] == "verified"])
        pending = len([r for r in self.reports.values() if r["status"] == "pending"])
        rejected = len([r for r in self.reports.values() if r["status"] == "rejected"])
        
        # Count unique reported sites (unique URLs)
        unique_urls = len(set(r["url"] for r in self.reports.values()))
        
        # Count active reporters (unique reporter names, excluding Anonymous)
        active_reporters = len(set(
            r["reporter_name"] 
            for r in self.reports.values() 
            if r["reporter_name"] not in ["Anonymous", "Anonymous User"]
        ))
        
        # Simulated sites blocked (80% of verified reports)
        sites_blocked = int(verified * 0.8)
        
        return {
            "total_reports": total_reports,
            "total_reported": unique_urls,
            "sites_blocked": sites_blocked,
            "active_reporters": active_reporters,
            "verified_judol": verified,
            "pending_verification": pending,
            "rejected": rejected
        }
    
    def get_recent_verified(self, limit: int = 5) -> List[Dict]:
        """Get recently verified reports"""
        verified = [r for r in self.reports.values() if r["status"] == "verified"]
        verified.sort(key=lambda x: x["verified_at"] or "", reverse=True)
        
        return [
            {
                "url": r["url"],
                "classification": r["classification"],
                "verified_at": r["verified_at"],
                "platform": r["platform"]
            }
            for r in verified[:limit]
        ]
    
    def get_top_reporters(self, limit: int = 10) -> List[Dict]:
        """Get top reporters leaderboard"""
        # Filter out anonymous
        leaderboard = {
            name: count 
            for name, count in self.leaderboard.items() 
            if name not in ["Anonymous", "Anonymous User"]
        }
        
        sorted_reporters = sorted(
            leaderboard.items(), 
            key=lambda x: x[1], 
            reverse=True
        )
        
        return [
            {"name": name, "reports": count}
            for name, count in sorted_reporters[:limit]
        ]
    
    def get_platform_breakdown(self) -> List[Dict]:
        """Get report count by platform"""
        platforms = defaultdict(int)
        
        for report in self.reports.values():
            platform = report.get("platform", "other")
            platforms[platform] += 1
        
        total = len(self.reports)
        
        result = [
            {
                "platform": platform,
                "count": count,
                "percentage": round((count / total * 100) if total > 0 else 0, 1)
            }
            for platform, count in platforms.items()
        ]
        
        # Sort by count descending
        result.sort(key=lambda x: x["count"], reverse=True)
        
        return result
    
    def get_weekly_trend(self) -> List[Dict]:
        """Get 7-day report trend"""
        today = datetime.now()
        trend = []
        
        for i in range(6, -1, -1):
            date = today - timedelta(days=i)
            date_str = date.strftime("%Y-%m-%d")
            day_name = date.strftime("%a")
            
            # Count reports on this day
            count = len([
                r for r in self.reports.values()
                if r["created_at"].startswith(date_str)
            ])
            
            trend.append({
                "date": date_str,
                "day": day_name,
                "count": count
            })
        
        return trend
    
    def seed_demo_data(self):
        """Seed with demo data for testing"""
        demo_reports = [
            {
                "url": "https://gacor77.net",
                "platform": "instagram",
                "content_type": "link",
                "username": "@slot_gacor_77",
                "description": "Akun Instagram promosi link deposit judol dengan bonus welcome",
                "reporter_name": "Budi Santoso"
            },
            {
                "url": "https://maxwin88.com",
                "platform": "tiktok",
                "content_type": "video",
                "username": "@maxwin88_official",
                "description": "Video TikTok tutorial cara menang slot dengan link di bio",
                "reporter_name": "Siti Nurhaliza"
            },
            {
                "url": "https://slot-online-terpercaya.net",
                "platform": "facebook",
                "content_type": "ad",
                "username": "",
                "description": "Iklan Facebook menawarkan bonus deposit 200%",
                "reporter_name": "Ahmad Fauzi"
            },
            {
                "url": "https://t.me/judol_official",
                "platform": "telegram",
                "content_type": "group",
                "username": "@judol_official",
                "description": "Channel Telegram dengan ribuan member, share link judol setiap hari",
                "reporter_name": "Rina Wijaya"
            },
            {
                "url": "https://wa.me/628123456789",
                "platform": "whatsapp",
                "content_type": "group",
                "username": "",
                "description": "Grup WhatsApp undian berhadiah palsu, akhirnya mengarah ke situs judol",
                "reporter_name": "Budi Santoso"
            },
            {
                "url": "https://slotgacor-hari-ini.com",
                "platform": "twitter",
                "content_type": "post",
                "username": "@SlotGacorID",
                "description": "Akun Twitter promosi bocoran RTP slot gacor hari ini",
                "reporter_name": "Anonymous User"
            },
        ]
        
        for report_data in demo_reports:
            report = self.create_report(report_data)
            
            # Verify some reports
            if report["id"] in [f"NERE-{i:06d}" for i in [1, 2, 3, 5]]:
                self.verify_report(
                    report["id"], 
                    classification="DIRECT_JUDOL",
                    verified_by="System"
                )


# Global storage instance
nere_storage = NEREStorage()

# Seed demo data on initialization
nere_storage.seed_demo_data()
