"""
NERE Database Models & Schema
SQLite with SQLAlchemy ORM
"""

from sqlalchemy import create_engine, Column, String, Integer, DateTime, Text, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os

Base = declarative_base()

# ============================================================================
# DATABASE MODELS
# ============================================================================

class Report(Base):
    """
    Main table for storing public reports
    """
    __tablename__ = 'reports'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    report_id = Column(String(20), unique=True, nullable=False, index=True)  # NERE-000001
    
    # Report Content
    url = Column(Text, nullable=False)
    platform = Column(String(50), nullable=False)  # instagram, tiktok, etc.
    content_type = Column(String(50), nullable=False)  # link, ad, post, etc.
    username = Column(String(100), nullable=True)
    description = Column(Text, nullable=False)
    
    # Reporter Info (Optional & Anonymous)
    reporter_name = Column(String(100), default='Anonymous User')
    reporter_email = Column(String(100), nullable=True)
    
    # Status & Classification
    status = Column(String(20), default='pending')  # pending, verified, rejected
    classification = Column(String(50), nullable=True)  # DIRECT_JUDOL, DEFACE_FORWARD, SUSPECTED
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    verified_at = Column(DateTime, nullable=True)
    
    # Admin Actions
    verified_by = Column(String(100), nullable=True)
    rejection_reason = Column(Text, nullable=True)
    
    # Evidence (Future: File uploads)
    evidence_urls = Column(Text, nullable=True)  # JSON string of URLs
    
    # Metadata
    ip_hash = Column(String(64), nullable=True)  # Hashed IP for spam prevention
    is_spam = Column(Boolean, default=False)
    
    def __repr__(self):
        return f"<Report {self.report_id}: {self.status}>"
    
    def to_dict(self):
        """Convert to dictionary for API responses"""
        return {
            'id': self.id,
            'report_id': self.report_id,
            'url': self.url,
            'platform': self.platform,
            'content_type': self.content_type,
            'username': self.username,
            'description': self.description,
            'reporter_name': self.reporter_name,
            'reporter_email': self.reporter_email,
            'status': self.status,
            'classification': self.classification,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'verified_at': self.verified_at.isoformat() if self.verified_at else None,
            'verified_by': self.verified_by,
            'rejection_reason': self.rejection_reason,
            'evidence_urls': self.evidence_urls,
        }


class ReporterStats(Base):
    """
    Table for tracking reporter statistics (leaderboard)
    """
    __tablename__ = 'reporter_stats'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    reporter_name = Column(String(100), unique=True, nullable=False, index=True)
    report_count = Column(Integer, default=0)
    verified_count = Column(Integer, default=0)
    rejected_count = Column(Integer, default=0)
    last_report_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<ReporterStats {self.reporter_name}: {self.report_count} reports>"
    
    def to_dict(self):
        return {
            'name': self.reporter_name,
            'reports': self.report_count,
            'verified': self.verified_count,
            'rejected': self.rejected_count,
            'last_report': self.last_report_at.isoformat() if self.last_report_at else None
        }


class DailyStats(Base):
    """
    Table for tracking daily statistics (for trend charts)
    """
    __tablename__ = 'daily_stats'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    date = Column(String(10), unique=True, nullable=False, index=True)  # YYYY-MM-DD
    total_reports = Column(Integer, default=0)
    verified_reports = Column(Integer, default=0)
    rejected_reports = Column(Integer, default=0)
    pending_reports = Column(Integer, default=0)
    
    def __repr__(self):
        return f"<DailyStats {self.date}: {self.total_reports} reports>"
    
    def to_dict(self):
        return {
            'date': self.date,
            'total': self.total_reports,
            'verified': self.verified_reports,
            'rejected': self.rejected_reports,
            'pending': self.pending_reports
        }


# ============================================================================
# DATABASE SETUP & CONNECTION
# ============================================================================

class NEREDatabase:
    """
    Database manager for NERE module
    """
    
    def __init__(self, db_path='nere_reports.db'):
        """
        Initialize database connection
        
        Args:
            db_path: Path to SQLite database file
        """
        self.db_path = db_path
        self.engine = create_engine(f'sqlite:///{db_path}', echo=False)
        self.SessionLocal = sessionmaker(bind=self.engine)
        
        # Create tables if they don't exist
        Base.metadata.create_all(self.engine)
        
        print(f"✅ NERE Database initialized: {db_path}")
    
    def get_session(self):
        """Get a new database session"""
        return self.SessionLocal()
    
    def init_demo_data(self):
        """Initialize with demo data (for first time setup)"""
        session = self.get_session()
        
        try:
            # Check if we already have data
            existing = session.query(Report).first()
            if existing:
                print("⚠️  Demo data already exists, skipping...")
                return
            
            # Demo reports
            demo_reports = [
                {
                    'report_id': 'NERE-000001',
                    'url': 'https://instagram.com/p/slot88_gacor',
                    'platform': 'instagram',
                    'content_type': 'post',
                    'username': '@slot88_gacor',
                    'description': 'Akun Instagram mempromosikan link judi slot dengan janji maxwin. Ada link di bio mengarah ke situs judi.',
                    'reporter_name': 'Anonymous User',
                    'status': 'verified',
                    'classification': 'DIRECT_JUDOL',
                    'verified_by': 'Admin',
                    'verified_at': datetime.utcnow()
                },
                {
                    'report_id': 'NERE-000002',
                    'url': 'https://tiktok.com/@maxwin_official/video/12345',
                    'platform': 'tiktok',
                    'content_type': 'video',
                    'username': '@maxwin_official',
                    'description': 'Video TikTok berisi testimoni kemenangan judi online. Link judi di caption.',
                    'reporter_name': 'Anonymous User',
                    'status': 'verified',
                    'classification': 'DIRECT_JUDOL',
                    'verified_by': 'Admin',
                    'verified_at': datetime.utcnow()
                },
                {
                    'report_id': 'NERE-000003',
                    'url': 'https://facebook.com/groups/slot-gacor-2024',
                    'platform': 'facebook',
                    'content_type': 'group',
                    'username': 'Slot Gacor 2024',
                    'description': 'Grup Facebook khusus diskusi judi slot. Admin membagikan link deposit setiap hari.',
                    'reporter_name': 'Anonymous User',
                    'status': 'verified',
                    'classification': 'DIRECT_JUDOL',
                    'verified_by': 'Admin',
                    'verified_at': datetime.utcnow()
                },
                {
                    'report_id': 'NERE-000004',
                    'url': 'https://t.me/judol_official',
                    'platform': 'telegram',
                    'content_type': 'channel',
                    'username': '@judol_official',
                    'description': 'Channel Telegram dengan 10K+ member, posting link judi setiap jam.',
                    'reporter_name': 'Anonymous User',
                    'status': 'pending',
                    'classification': None,
                },
                {
                    'report_id': 'NERE-000005',
                    'url': 'https://wa.me/628123456789',
                    'platform': 'whatsapp',
                    'content_type': 'chat',
                    'username': '628123456789',
                    'description': 'Nomor WhatsApp yang menyebarkan link judi melalui grup dan broadcast.',
                    'reporter_name': 'Anonymous User',
                    'status': 'verified',
                    'classification': 'DIRECT_JUDOL',
                    'verified_by': 'Admin',
                    'verified_at': datetime.utcnow()
                },
                {
                    'report_id': 'NERE-000006',
                    'url': 'https://twitter.com/slotgacor88',
                    'platform': 'twitter',
                    'content_type': 'profile',
                    'username': '@slotgacor88',
                    'description': 'Akun Twitter promosi judi dengan ribuan follower. Tweet berisi link alternatif setiap hari.',
                    'reporter_name': 'Anonymous User',
                    'status': 'pending',
                    'classification': None,
                }
            ]
            
            for report_data in demo_reports:
                report = Report(**report_data)
                session.add(report)
            
            # Update reporter stats
            reporter = ReporterStats(
                reporter_name='Anonymous User',
                report_count=6,
                verified_count=4,
                rejected_count=0,
                last_report_at=datetime.utcnow()
            )
            session.add(reporter)
            
            # Update daily stats (last 7 days)
            from datetime import timedelta
            today = datetime.utcnow().date()
            
            for i in range(7):
                date = today - timedelta(days=6-i)
                daily = DailyStats(
                    date=date.strftime('%Y-%m-%d'),
                    total_reports=i * 5 + 10,
                    verified_reports=i * 3 + 5,
                    rejected_reports=i + 2,
                    pending_reports=i * 2 + 3
                )
                session.add(daily)
            
            session.commit()
            print("✅ Demo data created successfully!")
            
        except Exception as e:
            session.rollback()
            print(f"❌ Error creating demo data: {e}")
            raise
        finally:
            session.close()
    
    def close(self):
        """Close database connection"""
        self.engine.dispose()
        print("🔒 Database connection closed")


# ============================================================================
# QUICK TEST
# ============================================================================

if __name__ == '__main__':
    print("🚀 Testing NERE Database...")
    
    # Initialize database
    db = NEREDatabase('test_nere.db')
    
    # Create demo data
    db.init_demo_data()
    
    # Test query
    session = db.get_session()
    reports = session.query(Report).all()
    print(f"\n📊 Total reports: {len(reports)}")
    
    for report in reports:
        print(f"  - {report.report_id}: {report.status} ({report.platform})")
    
    session.close()
    db.close()
    
    print("\n✅ Database test completed!")
