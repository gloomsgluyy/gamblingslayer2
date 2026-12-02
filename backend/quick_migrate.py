"""
Quick NERE Migration Script
Save this as: backend/quick_migrate.py
Run: py quick_migrate.py
"""

import os
import sys

# Add app directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

from services.nere_database import NEREDatabase
from services.nere_storage_db import NEREStorageDB


def quick_migrate():
    """Quick migration to database"""
    
    print("=" * 70)
    print("🚀 NERE Quick Migration - In-Memory → SQLite")
    print("=" * 70)
    
    # Set database path in backend directory
    db_path = os.path.join(os.path.dirname(__file__), 'nere_reports.db')
    
    # Check if exists
    if os.path.exists(db_path):
        print(f"\n⚠️  Database already exists: {db_path}")
        print("Delete it? (y/n): ", end='')
        if input().lower() == 'y':
            os.remove(db_path)
            print("🗑️  Removed old database")
        else:
            print("❌ Cancelled")
            return
    
    # Step 1: Create database
    print("\n📦 Creating database...")
    db = NEREDatabase(db_path)
    print("✅ Database created")
    
    # Step 2: Add demo data
    print("\n📦 Adding demo data...")
    db.init_demo_data()
    print("✅ Demo data added (6 reports)")
    
    # Step 3: Test storage
    print("\n📦 Testing storage service...")
    storage = NEREStorageDB(db_path)
    
    reports = storage.get_reports()
    stats = storage.get_stats()
    
    print(f"  ✓ Total reports: {reports['total']}")
    print(f"  ✓ Pending: {stats['pending_verification']}")
    print(f"  ✓ Verified: {stats['verified_judol']}")
    print(f"  ✓ Rejected: {stats['rejected']}")
    
    # Step 4: Test create
    print("\n📦 Testing report creation...")
    new_report = storage.create_report({
        'url': 'https://test-migration.com',
        'platform': 'instagram',
        'content_type': 'post',
        'description': 'Test report untuk verifikasi migration berhasil dengan sempurna!',
        'reporter_name': 'Migration Test User'
    })
    print(f"  ✅ Created test report: {new_report['report_id']}")
    
    # Step 5: Test verify
    print("\n📦 Testing verification...")
    verified = storage.verify_report(
        new_report['report_id'],
        'DIRECT_JUDOL',
        'Test Admin'
    )
    print(f"  ✅ Verified as: {verified['classification']}")
    
    print("\n" + "=" * 70)
    print("✅ MIGRATION COMPLETED!")
    print("=" * 70)
    print(f"\n💾 Database: {os.path.basename(db_path)}")
    print(f"📊 Total records: {reports['total'] + 1}")
    print("\n🎯 Next steps:")
    print("  1. Update nere_routes.py:")
    print("     from app.services.nere_storage_db import NEREStorageDB")
    print("     nere_storage = NEREStorageDB('nere_reports.db')")
    print("  2. Restart backend: py -m main")
    print("  3. Test API: http://localhost:8000/api/nere/stats")
    print("\n✨ Done! Your database is ready to use.")


if __name__ == '__main__':
    try:
        quick_migrate()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
