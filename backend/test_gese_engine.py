"""
Quick GESE Engine Test & Fix (CORRECTED VERSION)
Run this to check if GESE engine works
"""

import sys
import os

def test_imports():
    """Test all required imports"""
    print("=" * 60)
    print("🧪 TESTING IMPORTS...")
    print("=" * 60)
    
    required_modules = {
        'selenium': 'selenium',
        'webdriver_manager': 'webdriver-manager',
        'bs4': 'beautifulsoup4',
        'requests': 'requests',
    }
    
    missing = []
    
    for module, package in required_modules.items():
        try:
            __import__(module)
            print(f"✅ {module} - OK")
        except ImportError:
            print(f"❌ {module} - MISSING")
            missing.append(package)
    
    if missing:
        print("\n⚠️ Missing packages. Install with:")
        print(f"pip install {' '.join(missing)}")
        return False
    
    print("\n✅ All imports OK!\n")
    return True

def test_gese_engine():
    """Test GESE engine basic functionality"""
    print("=" * 60)
    print("🔍 TESTING GESE ENGINE...")
    print("=" * 60)
    
    try:
        from app.services.gese_engine import GESEUltraDetector
        print("✅ GESE engine imported successfully")
        
        # Try to initialize
        print("\n🚀 Initializing detector...")
        detector = GESEUltraDetector(headless=True)
        print("✅ Detector initialized")
        
        # Set test keywords (only 1 for quick test)
        detector.search_keywords = ["slot gacor"]
        print(f"✅ Keywords set: {detector.search_keywords}")
        
        # Try a small test
        print("\n🔬 Running small test (1 keyword)...")
        print("   This may take 1-2 minutes...")
        
        # CORRECTED: Only use max_keywords parameter
        results = detector.run_smart_detection(max_keywords=1)
        
        print("\n📊 TEST RESULTS:")
        stats = results.get('statistics', {})
        print(f"   Total searched: {stats.get('total_searched', 0)}")
        print(f"   Suspected sites: {stats.get('suspected_sites', 0)}")
        print(f"   Confirmed judol: {stats.get('confirmed_judol', 0)}")
        
        # Check if we got results
        detection_results = results.get('detection_results', {})
        direct_judol = detection_results.get('direct_judol', [])
        deface_forward = detection_results.get('deface_forward', [])
        
        print(f"\n🎯 DETECTIONS:")
        print(f"   Direct Judol: {len(direct_judol)}")
        print(f"   Deface Forward: {len(deface_forward)}")
        
        if direct_judol:
            print(f"\n📄 Sample Direct Judol:")
            for i, det in enumerate(direct_judol[:3], 1):
                print(f"   {i}. {det.get('title', 'N/A')}")
                print(f"      URL: {det.get('url', 'N/A')}")
        
        if deface_forward:
            print(f"\n📄 Sample Deface Forward:")
            for i, det in enumerate(deface_forward[:3], 1):
                print(f"   {i}. {det.get('title', 'N/A')}")
                print(f"      URL: {det.get('url', 'N/A')}")
        
        # Close detector
        detector.close()
        print("\n✅ Detector closed")
        
        if direct_judol or deface_forward:
            print("\n" + "=" * 60)
            print("✅ GESE ENGINE WORKING!")
            print("=" * 60)
            return True
        else:
            print("\n⚠️ No results found. Possible issues:")
            print("   1. Google might be blocking requests")
            print("   2. Keywords might not match gambling sites")
            print("   3. Network issues")
            print("\n   Try running with different keywords or check FIX_GUIDE.md")
            return False
            
    except ImportError as e:
        print(f"❌ Failed to import GESE engine: {e}")
        print("\n   Make sure you're in the backend directory:")
        print("   cd C:\\Users\\Glooms\\Desktop\\gambling-slayer\\backend")
        return False
    except Exception as e:
        print(f"❌ Error testing GESE engine: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    print("\n" + "=" * 60)
    print("🎯 GESE ENGINE TEST SUITE (CORRECTED)")
    print("=" * 60 + "\n")
    
    # Step 1: Test imports
    if not test_imports():
        print("\n❌ Fix missing packages first!")
        sys.exit(1)
    
    # Step 2: Test GESE engine
    if not test_gese_engine():
        print("\n⚠️ GESE engine test failed!")
        print("\nNext steps:")
        print("1. Check FIX_GUIDE.md for Google blocking solutions")
        print("2. Try different keywords")
        print("3. Check if Chrome/ChromeDriver installed correctly")
        sys.exit(1)
    
    print("\n" + "=" * 60)
    print("✅ ALL TESTS PASSED!")
    print("=" * 60)
    print("\n🚀 GESE Engine is ready to use with API!")
    print("\nNext: Restart backend server and try scan from frontend!")

if __name__ == "__main__":
    main()