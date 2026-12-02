"""
NERE Storage Service - Database Version (FIXED)
Replaces in-memory storage with SQLite persistence
"""

from datetime import datetime, timedelta
from typing import Dict, List, Optional
import hashlib
from sqlalchemy import desc, func

# Import database models
import sys
import os
sys.path.append(os.path.dirname(__file__))

from nere_database import NEREDatabase, Report, ReporterStats, DailyStats


class NEREStorageDB:
    """
    Database-backed storage for NERE reports
    Replaces the in-memory storage with persistent SQLite
    """
    
    def __init__(self, db_path='nere_reports.db'):
        """Initialize database connection"""
        self.db = NEREDatabase(db_path)
        print(f"✅ NERE Storage initialized with database: {db_path}")
    
    # ========================================================================
    # REPORT MANAGEMENT
    # ========================================================================
    
    def create_report(self, report_data: Dict) -> Dict:
        """
        Create a new report
        
        Args:
            report_data: Dictionary containing report information
            
        Returns:
            Created report as dictionary
        """
        session = self.db.get_session()
        
        try:
            # Generate report ID
            report_id = self._generate_report_id(session)
            
            # Create report object
            report = Report(
                report_id=report_id,
                url=report_data.get('url'),
                platform=report_data.get('platform'),
                content_type=report_data.get('content_type'),
                username=report_data.get('username'),
                description=report_data.get('description'),
                reporter_name=report_data.get('reporter_name', 'Anonymous User'),
                reporter_email=report_data.get('reporter_email'),
                status='pending',
                created_at=datetime.utcnow()
            )
            
            # Optional: Hash IP for spam prevention (if provided)
            if 'reporter_ip' in report_data:
                report.ip_hash = hashlib.sha256(
                    report_data['reporter_ip'].encode()
                ).hexdigest()
            
            session.add(report)
            session.commit()
            
            # Update reporter stats
            self._update_reporter_stats(
                session, 
                report.reporter_name, 
                increment_total=True
            )
            
            # Update daily stats
            self._update_daily_stats(session, increment_total=True)
            
            result = report.to_dict()
            
            print(f"✅ Report created: {report_id}")
            return result
            
        except Exception as e:
            session.rollback()
            print(f"❌ Error creating report: {e}")
            raise
        finally:
            session.close()
    
    def get_report(self, report_id: str) -> Optional[Dict]:
        """Get a single report by ID"""
        session = self.db.get_session()
        
        try:
            report = session.query(Report).filter(
                Report.report_id == report_id
            ).first()
            
            if report:
                return report.to_dict()
            return None
            
        finally:
            session.close()
    
    def get_reports(self, 
                    status: Optional[str] = None,
                    platform: Optional[str] = None,
                    limit: int = 50,
                    offset: int = 0) -> Dict:
        """
        Get filtered list of reports
        
        Args:
            status: Filter by status (pending, verified, rejected)
            platform: Filter by platform
            limit: Maximum number of results
            offset: Pagination offset
            
        Returns:
            Dictionary with reports and total count
        """
        session = self.db.get_session()
        
        try:
            query = session.query(Report)
            
            # Apply filters
            if status:
                query = query.filter(Report.status == status)
            if platform:
                query = query.filter(Report.platform == platform)
            
            # Get total count
            total = query.count()
            
            # Get paginated results
            reports = query.order_by(desc(Report.created_at))\
                          .limit(limit)\
                          .offset(offset)\
                          .all()
            
            return {
                'total': total,
                'reports': [r.to_dict() for r in reports]
            }
            
        finally:
            session.close()
    
    def verify_report(self, 
                      report_id: str, 
                      classification: str,
                      verified_by: str = 'Admin') -> Dict:
        """
        Verify a report and set classification
        
        Args:
            report_id: Report ID to verify
            classification: DIRECT_JUDOL, DEFACE_FORWARD, or SUSPECTED
            verified_by: Name of admin who verified
            
        Returns:
            Updated report
        """
        session = self.db.get_session()
        
        try:
            report = session.query(Report).filter(
                Report.report_id == report_id
            ).first()
            
            if not report:
                raise ValueError(f"Report {report_id} not found")
            
            # Update report
            report.status = 'verified'
            report.classification = classification
            report.verified_by = verified_by
            report.verified_at = datetime.utcnow()
            
            session.commit()
            
            # Update reporter stats
            self._update_reporter_stats(
                session,
                report.reporter_name,
                increment_verified=True
            )
            
            # Update daily stats
            self._update_daily_stats(session, increment_verified=True)
            
            print(f"✅ Report verified: {report_id} as {classification}")
            return report.to_dict()
            
        except Exception as e:
            session.rollback()
            print(f"❌ Error verifying report: {e}")
            raise
        finally:
            session.close()
    
    def reject_report(self, 
                      report_id: str, 
                      reason: str,
                      rejected_by: str = 'Admin') -> Dict:
        """
        Reject a report
        
        Args:
            report_id: Report ID to reject
            reason: Reason for rejection
            rejected_by: Name of admin who rejected
            
        Returns:
            Updated report
        """
        session = self.db.get_session()
        
        try:
            report = session.query(Report).filter(
                Report.report_id == report_id
            ).first()
            
            if not report:
                raise ValueError(f"Report {report_id} not found")
            
            # Update report
            report.status = 'rejected'
            report.rejection_reason = reason
            report.verified_by = rejected_by
            report.verified_at = datetime.utcnow()
            
            session.commit()
            
            # Update reporter stats
            self._update_reporter_stats(
                session,
                report.reporter_name,
                increment_rejected=True
            )
            
            # Update daily stats
            self._update_daily_stats(session, increment_rejected=True)
            
            print(f"✅ Report rejected: {report_id}")
            return report.to_dict()
            
        except Exception as e:
            session.rollback()
            print(f"❌ Error rejecting report: {e}")
            raise
        finally:
            session.close()
    
    # ========================================================================
    # STATISTICS
    # ========================================================================
    
    def get_stats(self) -> Dict:
        """Get overall statistics"""
        session = self.db.get_session()
        
        try:
            total = session.query(Report).count()
            pending = session.query(Report).filter(Report.status == 'pending').count()
            verified = session.query(Report).filter(Report.status == 'verified').count()
            rejected = session.query(Report).filter(Report.status == 'rejected').count()
            
            # Recent verified reports
            recent_verified = session.query(Report)\
                .filter(Report.status == 'verified')\
                .order_by(desc(Report.verified_at))\
                .limit(10)\
                .all()
            
            # Top reporters
            top_reporters = session.query(ReporterStats)\
                .order_by(desc(ReporterStats.report_count))\
                .limit(10)\
                .all()
            
            # Calculate sites blocked (verified reports)
            sites_blocked = verified
            
            # Active reporters (reported in last 7 days)
            seven_days_ago = datetime.utcnow() - timedelta(days=7)
            active_reporters = session.query(ReporterStats)\
                .filter(ReporterStats.last_report_at >= seven_days_ago)\
                .count()
            
            return {
                'total_reports': total,
                'total_reported': total,  # Same as total for now
                'sites_blocked': sites_blocked,
                'active_reporters': active_reporters,
                'pending_verification': pending,
                'verified_judol': verified,
                'rejected': rejected,
                'recent_verified': [r.to_dict() for r in recent_verified],
                'top_reporters': [r.to_dict() for r in top_reporters]
            }
            
        finally:
            session.close()
    
    def get_platform_stats(self) -> List[Dict]:
        """Get statistics grouped by platform"""
        session = self.db.get_session()
        
        try:
            # Count reports by platform
            platform_counts = session.query(
                Report.platform,
                func.count(Report.id).label('count')
            ).group_by(Report.platform).all()
            
            total = sum(count for _, count in platform_counts)
            
            result = []
            for platform, count in platform_counts:
                result.append({
                    'platform': platform,
                    'count': count,
                    'percentage': round((count / total * 100) if total > 0 else 0, 1)
                })
            
            # Sort by count descending
            result.sort(key=lambda x: x['count'], reverse=True)
            
            return result
            
        finally:
            session.close()
    
    def get_trend_data(self, days: int = 7) -> List[Dict]:
        """Get daily trend data for the last N days"""
        session = self.db.get_session()
        
        try:
            end_date = datetime.utcnow().date()
            start_date = end_date - timedelta(days=days-1)
            
            # Get daily stats
            stats = session.query(DailyStats)\
                .filter(DailyStats.date >= start_date.strftime('%Y-%m-%d'))\
                .order_by(DailyStats.date)\
                .all()
            
            # Fill in missing dates with zeros
            result = []
            for i in range(days):
                date = start_date + timedelta(days=i)
                date_str = date.strftime('%Y-%m-%d')
                
                # Find matching stat
                matching_stat = next((s for s in stats if s.date == date_str), None)
                
                if matching_stat:
                    result.append({
                        'date': date_str,
                        'day': date.strftime('%a'),
                        'count': matching_stat.total_reports
                    })
                else:
                    result.append({
                        'date': date_str,
                        'day': date.strftime('%a'),
                        'count': 0
                    })
            
            return result
            
        finally:
            session.close()
    
    def get_recent_reports(self, limit: int = 10) -> List[Dict]:
        """Get recent verified reports for live feed"""
        session = self.db.get_session()
        
        try:
            reports = session.query(Report)\
                .filter(Report.status == 'verified')\
                .order_by(desc(Report.verified_at))\
                .limit(limit)\
                .all()
            
            result = []
            for report in reports:
                result.append({
                    'platform': report.platform,
                    'content_type': report.content_type,
                    'description': report.description[:100] + '...' if len(report.description) > 100 else report.description,
                    'time': self._time_ago(report.verified_at)
                })
            
            return result
            
        finally:
            session.close()
    
    def get_leaderboard(self, limit: int = 10) -> List[Dict]:
        """Get top reporters"""
        session = self.db.get_session()
        
        try:
            reporters = session.query(ReporterStats)\
                .order_by(desc(ReporterStats.report_count))\
                .limit(limit)\
                .all()
            
            return [r.to_dict() for r in reporters]
            
        finally:
            session.close()
    
    # ========================================================================
    # COMPATIBILITY METHODS (for API that expects in-memory format)
    # ========================================================================
    
    def get_all_reports(self, status: Optional[str] = None, limit: int = 50) -> List[Dict]:
        """
        Get all reports (compatibility method)
        Returns list instead of dict for backward compatibility
        """
        result = self.get_reports(status=status, limit=limit)
        return result['reports']
    
    # ========================================================================
    # HELPER METHODS
    # ========================================================================
    
    def _generate_report_id(self, session) -> str:
        """Generate next report ID (NERE-XXXXXX)"""
        # Get last report
        last_report = session.query(Report)\
            .order_by(desc(Report.id))\
            .first()
        
        if last_report:
            # Extract number from last ID
            last_num = int(last_report.report_id.split('-')[1])
            new_num = last_num + 1
        else:
            new_num = 1
        
        return f"NERE-{new_num:06d}"
    
    def _update_reporter_stats(self, 
                                session, 
                                reporter_name: str,
                                increment_total: bool = False,
                                increment_verified: bool = False,
                                increment_rejected: bool = False):
        """Update or create reporter statistics - FIXED VERSION"""
        stats = session.query(ReporterStats).filter(
            ReporterStats.reporter_name == reporter_name
        ).first()
        
        if not stats:
            # ✅ FIX: Initialize all counters to 0
            stats = ReporterStats(
                reporter_name=reporter_name,
                report_count=0,
                verified_count=0,
                rejected_count=0
            )
            session.add(stats)
        
        # ✅ FIX: Safe increment with None check
        if increment_total:
            stats.report_count = (stats.report_count or 0) + 1
            stats.last_report_at = datetime.utcnow()
        
        if increment_verified:
            stats.verified_count = (stats.verified_count or 0) + 1
        
        if increment_rejected:
            stats.rejected_count = (stats.rejected_count or 0) + 1
        
        session.commit()
    
    def _update_daily_stats(self,
                            session,
                            increment_total: bool = False,
                            increment_verified: bool = False,
                            increment_rejected: bool = False):
        """Update daily statistics - FIXED VERSION"""
        today = datetime.utcnow().date().strftime('%Y-%m-%d')
        
        stats = session.query(DailyStats).filter(
            DailyStats.date == today
        ).first()
        
        if not stats:
            # ✅ FIX: Initialize all counters to 0
            stats = DailyStats(
                date=today,
                total_reports=0,
                verified_reports=0,
                rejected_reports=0,
                pending_reports=0
            )
            session.add(stats)
        
        # ✅ FIX: Safe increment/decrement with None check
        if increment_total:
            stats.total_reports = (stats.total_reports or 0) + 1
            stats.pending_reports = (stats.pending_reports or 0) + 1
        
        if increment_verified:
            stats.verified_reports = (stats.verified_reports or 0) + 1
            stats.pending_reports = max((stats.pending_reports or 0) - 1, 0)
        
        if increment_rejected:
            stats.rejected_reports = (stats.rejected_reports or 0) + 1
            stats.pending_reports = max((stats.pending_reports or 0) - 1, 0)
        
        session.commit()
    
    def _time_ago(self, dt: datetime) -> str:
        """Convert datetime to relative time string"""
        if not dt:
            return 'unknown'
        
        now = datetime.utcnow()
        diff = now - dt
        
        seconds = diff.total_seconds()
        
        if seconds < 60:
            return 'just now'
        elif seconds < 3600:
            minutes = int(seconds / 60)
            return f'{minutes} minute{"s" if minutes > 1 else ""} ago'
        elif seconds < 86400:
            hours = int(seconds / 3600)
            return f'{hours} hour{"s" if hours > 1 else ""} ago'
        else:
            days = int(seconds / 86400)
            return f'{days} day{"s" if days > 1 else ""} ago'


# ============================================================================
# QUICK TEST
# ============================================================================

if __name__ == '__main__':
    print("🚀 Testing NERE Storage with Database...")
    
    # Initialize storage
    storage = NEREStorageDB('test_storage.db')
    
    # Initialize demo data
    storage.db.init_demo_data()
    
    # Test: Get all reports
    reports = storage.get_reports()
    print(f"\n📊 Total reports: {reports['total']}")
    
    # Test: Get stats
    stats = storage.get_stats()
    print(f"\n📈 Stats:")
    print(f"  Total: {stats['total_reports']}")
    print(f"  Pending: {stats['pending_verification']}")
    print(f"  Verified: {stats['verified_judol']}")
    
    # Test: Create new report
    new_report = storage.create_report({
        'url': 'https://test.com',
        'platform': 'instagram',
        'content_type': 'link',
        'description': 'Test report dengan deskripsi minimal 20 karakter untuk validasi',
        'reporter_name': 'Test User'
    })
    print(f"\n✅ New report created: {new_report['report_id']}")
    
    # Test: Verify report
    verified = storage.verify_report(new_report['report_id'], 'DIRECT_JUDOL', 'Test Admin')
    print(f"✅ Report verified as: {verified['classification']}")
    
    # Test: Get platform stats
    platform_stats = storage.get_platform_stats()
    print(f"\n📊 Platform breakdown:")
    for stat in platform_stats:
        print(f"  {stat['platform']}: {stat['count']} ({stat['percentage']}%)")
    
    print("\n✅ Storage test completed!")