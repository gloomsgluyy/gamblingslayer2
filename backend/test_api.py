#!/usr/bin/env python3
"""
API Testing Script - Gambling Slayer GESE
Test all endpoints to ensure API is working correctly
"""

import requests
import json
from datetime import datetime
import time

# Configuration
BASE_URL = "http://localhost:8000"
API_URL = f"{BASE_URL}/api"

def print_section(title):
    """Print section header"""
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70)

def test_endpoint(method, endpoint, data=None, params=None):
    """Test an API endpoint"""
    url = f"{BASE_URL}{endpoint}"
    
    try:
        print(f"\n🔍 Testing: {method.upper()} {endpoint}")
        
        if method.upper() == "GET":
            response = requests.get(url, params=params, timeout=5)
        elif method.upper() == "POST":
            response = requests.post(url, json=data, timeout=5)
        else:
            print(f"❌ Unsupported method: {method}")
            return None
        
        # Print status
        status_emoji = "✅" if response.status_code == 200 else "❌"
        print(f"{status_emoji} Status Code: {response.status_code}")
        
        # Print response
        try:
            response_data = response.json()
            print(f"📄 Response:")
            print(json.dumps(response_data, indent=2, ensure_ascii=False)[:500])
            if len(json.dumps(response_data)) > 500:
                print("   ... (truncated)")
            return response_data
        except:
            print(f"📄 Response: {response.text[:200]}")
            return None
            
    except requests.exceptions.ConnectionError:
        print("❌ Connection Error: Is the server running?")
        print(f"   Start server with: python main.py")
        return None
    except requests.exceptions.Timeout:
        print("❌ Timeout: Server took too long to respond")
        return None
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

def main():
    print("="*70)
    print("🧪 API TESTING - GAMBLING SLAYER GESE")
    print("="*70)
    print(f"   Base URL: {BASE_URL}")
    print(f"   Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*70)
    
    # Test 1: Root endpoint
    print_section("TEST 1: Root Endpoint")
    test_endpoint("GET", "/")
    
    # Test 2: Health check
    print_section("TEST 2: Health Check")
    test_endpoint("GET", "/health")
    
    # Test 3: API Info
    print_section("TEST 3: API Info")
    test_endpoint("GET", "/api/info")
    
    # Test 4: Statistics
    print_section("TEST 4: Get Statistics")
    test_endpoint("GET", "/api/stats")
    
    # Test 5: Recent detections
    print_section("TEST 5: Recent Detections")
    test_endpoint("GET", "/api/detections/recent", params={"limit": 5})
    
    # Test 6: Trigger manual scan
    print_section("TEST 6: Trigger GESE Scan")
    scan_data = {
        "keywords": ["gacor77", "slot88"],
        "max_results": 5,
        "headless": True
    }
    scan_response = test_endpoint("POST", "/api/gese/scan", data=scan_data)
    
    # Test 7: Check scan status
    if scan_response and "scan_id" in scan_response:
        print_section("TEST 7: Check Scan Status")
        scan_id = scan_response["scan_id"]
        test_endpoint("GET", f"/api/gese/scan/{scan_id}")
    
    # Test 8: Get detections with filters
    print_section("TEST 8: Get Detections (Filtered)")
    test_endpoint("GET", "/api/gese/detections", params={
        "classification": "DIRECT_JUDOL",
        "limit": 3
    })
    
    # Test 9: Get detection details
    print_section("TEST 9: Detection Details")
    test_endpoint("GET", "/api/gese/detections/det_1")
    
    # Test 10: NERE Report submission
    print_section("TEST 10: Submit NERE Report")
    report_data = {
        "url": "https://example-judol.com",
        "description": "Situs ini menawarkan slot online dengan deposit minimal 10rb",
        "reporter_name": "Tester",
        "reporter_email": "test@example.com",
        "evidence_type": "url"
    }
    report_response = test_endpoint("POST", "/api/nere/report", data=report_data)
    
    # Test 11: Check NERE report status
    if report_response and "report_id" in report_response:
        print_section("TEST 11: Check NERE Report Status")
        report_id = report_response["report_id"]
        test_endpoint("GET", f"/api/nere/report/{report_id}")
    
    # Test 12: NERE Statistics
    print_section("TEST 12: NERE Statistics")
    test_endpoint("GET", "/api/nere/stats")
    
    # Test 13: Dashboard summary
    print_section("TEST 13: Dashboard Summary")
    test_endpoint("GET", "/api/dashboard/summary")
    
    # Test 14: Detection trends
    print_section("TEST 14: Detection Trends")
    test_endpoint("GET", "/api/dashboard/trends", params={"period": "7d"})
    
    # Test 15: Detailed health check
    print_section("TEST 15: Detailed Health Check")
    test_endpoint("GET", "/api/health/detailed")
    
    # Test 16: Export detections
    print_section("TEST 16: Export Detections")
    test_endpoint("GET", "/api/gese/export", params={"format": "json"})
    
    # Summary
    print("\n" + "="*70)
    print("✅ API TESTING COMPLETED!")
    print("="*70)
    print("\nNext steps:")
    print("1. Check API documentation: http://localhost:8000/docs")
    print("2. Test endpoints with Postman")
    print("3. Connect frontend to these endpoints")
    print("="*70)

def test_specific_endpoint():
    """Interactive testing for specific endpoints"""
    print("\n🎯 SPECIFIC ENDPOINT TESTER")
    print("="*70)
    
    endpoints = [
        ("1", "GET", "/", "Root endpoint"),
        ("2", "GET", "/health", "Health check"),
        ("3", "GET", "/api/stats", "Statistics"),
        ("4", "GET", "/api/gese/detections", "Get detections"),
        ("5", "POST", "/api/gese/scan", "Trigger scan"),
        ("6", "POST", "/api/nere/report", "Submit report"),
        ("7", "GET", "/api/dashboard/summary", "Dashboard"),
    ]
    
    print("\nAvailable endpoints:")
    for num, method, endpoint, desc in endpoints:
        print(f"  {num}. {method:4} {endpoint:30} - {desc}")
    
    print("\nOptions:")
    print("  a. Test all endpoints")
    print("  q. Quit")
    
    choice = input("\nEnter your choice: ").strip()
    
    if choice == 'a':
        main()
    elif choice == 'q':
        print("👋 Goodbye!")
    elif choice in [e[0] for e in endpoints]:
        endpoint_info = next(e for e in endpoints if e[0] == choice)
        _, method, endpoint, desc = endpoint_info
        
        print(f"\n🔍 Testing: {desc}")
        
        if method == "POST":
            if "scan" in endpoint:
                data = {
                    "keywords": ["gacor77"],
                    "max_results": 5,
                    "headless": True
                }
            elif "report" in endpoint:
                data = {
                    "url": "https://test-judol.com",
                    "description": "Test report"
                }
            else:
                data = {}
            test_endpoint(method, endpoint, data=data)
        else:
            test_endpoint(method, endpoint)
    else:
        print("❌ Invalid choice")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--interactive":
        test_specific_endpoint()
    else:
        print("\nRun with --interactive for menu mode")
        print("Starting full test suite...\n")
        time.sleep(2)
        main()
