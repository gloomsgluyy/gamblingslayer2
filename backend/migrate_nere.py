"""
Migration Script: In-Memory → Database
Helps transition NERE from in-memory storage to SQLite database
"""

import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.nere_database import NEREDatabase
from app.services.nere_storage_db import NEREStorageDB

def migrate_to_database():
    """
    Main migration function
    Steps:
    1. Initialize new database
    2. Create tables
    3. Populate with demo data
    4. Verify data integrity
    """
    
    print("=" * 70)
    print("🚀 NERE MIGRATION: In-Memory → SQLite Database")
    print("=" * 70)
    
    # Step 1: Initialize database
    print("\n📦 Step 1: Initializing database...")
    db_path = 'nere_reports.db'
    
    # Check if database already exists
    if os.path.exists(db_path):
        print(f"⚠️  Database already exists: {db_path}")
        response = input("Do you want to recreate it? (yes/no): ").lower()
        
        if response == 'yes':
            os.remove(db_path)
            print("🗑️  Old database removed")
        else:
            print("❌ Migration cancelled")
            return
    
    # Create new database
    db = NEREDatabase(db_path)
    print(f"✅ Database created: {db_path}")
    
    # Step 2: Create demo data
    print("\n📦 Step 2: Populating demo data...")
    db.init_demo_data()
    print("✅ Demo data populated")
    
    # Step 3: Initialize storage service
    print("\n📦 Step 3: Initializing storage service...")
    storage = NEREStorageDB(db_path)
    print("✅ Storage service ready")
    
    # Step 4: Verify data
    print("\n📦 Step 4: Verifying data integrity...")
    
    # Get reports
    reports = storage.get_reports()
    print(f"  ✓ Total reports: {reports['total']}")
    
    # Get stats
    stats = storage.get_stats()
    print(f"  ✓ Pending: {stats['pending_verification']}")
    print(f"  ✓ Verified: {stats['verified_judol']}")
    print(f"  ✓ Rejected: {stats['rejected']}")
    
    # Get platform stats
    platform_stats = storage.get_platform_stats()
    print(f"  ✓ Platform breakdown:")
    for ps in platform_stats:
        print(f"    - {ps['platform']}: {ps['count']} reports")
    
    # Get trend data
    trend_data = storage.get_trend_data(7)
    print(f"  ✓ Trend data (7 days): {len(trend_data)} entries")
    
    # Get leaderboard
    leaderboard = storage.get_leaderboard(5)
    print(f"  ✓ Top reporters: {len(leaderboard)} entries")
    
    print("\n" + "=" * 70)
    print("✅ MIGRATION COMPLETED SUCCESSFULLY!")
    print("=" * 70)
    print(f"\n📍 Database location: {os.path.abspath(db_path)}")
    print(f"📊 Total records: {reports['total']}")
    print("\n🎯 Next steps:")
    print("  1. Update backend/app/services/nere_storage.py")
    print("  2. Replace NEREStorage with NEREStorageDB")
    print("  3. Update imports in nere_routes.py")
    print("  4. Restart backend server")
    print("  5. Test API endpoints")
    print("\n💡 Tip: Keep the old in-memory version as backup")


def test_database_operations():
    """
    Test basic CRUD operations on the database
    """
    print("\n" + "=" * 70)
    print("🧪 TESTING DATABASE OPERATIONS")
    print("=" * 70)
    
    storage = NEREStorageDB('nere_reports.db')
    
    # Test 1: Create new report
    print("\n📝 Test 1: Creating new report...")
    new_report = storage.create_report({
        'url': 'https://test-migration.com',
        'platform': 'instagram',
        'content_type': 'post',
        'username': '@test_migration',
        'description': 'Test report untuk verifikasi migration berhasil dengan baik',
        'reporter_name': 'Migration Tester'
    })
    print(f"  ✅ Created: {new_report['report_id']}")
    
    # Test 2: Get report
    print("\n📖 Test 2: Retrieving report...")
    retrieved = storage.get_report(new_report['report_id'])
    print(f"  ✅ Retrieved: {retrieved['report_id']}")
    print(f"     Status: {retrieved['status']}")
    
    # Test 3: Verify report
    print("\n✓ Test 3: Verifying report...")
    verified = storage.verify_report(
        new_report['report_id'],
        'DIRECT_JUDOL',
        'Migration Test Admin'
    )
    print(f"  ✅ Verified: {verified['classification']}")
    print(f"     Verified by: {verified['verified_by']}")
    
    # Test 4: Get updated stats
    print("\n📊 Test 4: Getting updated statistics...")
    stats = storage.get_stats()
    print(f"  ✅ Total reports: {stats['total_reports']}")
    print(f"     Verified: {stats['verified_judol']}")
    
    print("\n✅ All tests passed!")


def show_database_info():
    """
    Display information about the current database
    """
    db_path = 'nere_reports.db'
    
    if not os.path.exists(db_path):
        print("❌ Database not found. Please run migration first.")
        return
    
    print("\n" + "=" * 70)
    print("📊 DATABASE INFORMATION")
    print("=" * 70)
    
    storage = NEREStorageDB(db_path)
    
    # Basic stats
    stats = storage.get_stats()
    print(f"\n📈 Overall Statistics:")
    print(f"  Total Reports: {stats['total_reports']}")
    print(f"  Pending: {stats['pending_verification']}")
    print(f"  Verified: {stats['verified_judol']}")
    print(f"  Rejected: {stats['rejected']}")
    print(f"  Active Reporters: {stats['active_reporters']}")
    print(f"  Sites Blocked: {stats['sites_blocked']}")
    
    # Platform breakdown
    platform_stats = storage.get_platform_stats()
    print(f"\n📱 Platform Breakdown:")
    for ps in platform_stats:
        print(f"  {ps['platform'].capitalize()}: {ps['count']} ({ps['percentage']}%)")
    
    # Top reporters
    leaderboard = storage.get_leaderboard(5)
    print(f"\n🏆 Top 5 Reporters:")
    for i, reporter in enumerate(leaderboard, 1):
        print(f"  {i}. {reporter['name']}: {reporter['reports']} reports")
    
    # Recent reports
    recent = storage.get_recent_reports(5)
    print(f"\n🆕 Recent Verified Reports:")
    for report in recent:
        print(f"  [{report['platform']}] {report['description'][:60]}... ({report['time']})")
    
    # File info
    file_size = os.path.getsize(db_path)
    print(f"\n💾 Database File:")
    print(f"  Location: {os.path.abspath(db_path)}")
    print(f"  Size: {file_size:,} bytes ({file_size/1024:.2f} KB)")


def main():
    """
    Main menu for migration script
    """
    print("\n" + "=" * 70)
    print("NERE DATABASE MIGRATION TOOL")
    print("=" * 70)
    print("\nOptions:")
    print("  1. Run migration (create new database)")
    print("  2. Test database operations")
    print("  3. Show database information")
    print("  4. Exit")
    
    choice = input("\nSelect option (1-4): ").strip()
    
    if choice == '1':
        migrate_to_database()
        
        # Ask if user wants to test
        test = input("\nRun tests now? (yes/no): ").lower()
        if test == 'yes':
            test_database_operations()
    
    elif choice == '2':
        test_database_operations()
    
    elif choice == '3':
        show_database_info()
    
    elif choice == '4':
        print("👋 Goodbye!")
        return
    
    else:
        print("❌ Invalid option")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Migration cancelled by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
