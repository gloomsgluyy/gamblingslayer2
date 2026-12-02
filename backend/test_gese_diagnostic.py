#!/usr/bin/env python3
"""
GESE ENGINE DIAGNOSTIC TEST
Checks why scan results might be empty
"""

import sys
import os
from pathlib import Path

print("="*70)
print("🔍 GESE ENGINE DIAGNOSTIC TEST")
print("="*70)

# Test 1: Check if we can import the module
print("\n[TEST 1] Checking imports...")
try:
    # Try to import selenium
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service
    from selenium.webdriver.chrome.options import Options
    from webdriver_manager.chrome import ChromeDriverManager
    print("✅ Selenium imported successfully")
    
    # Try to import beautifulsoup
    from bs4 import BeautifulSoup
    print("✅ BeautifulSoup imported successfully")
    
    # Try to import other dependencies
    import requests
    print("✅ Requests imported successfully")
    
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("   Run: pip install selenium beautifulsoup4 requests webdriver-manager")
    sys.exit(1)

# Test 2: Check .env file
print("\n[TEST 2] Checking .env configuration...")
try:
    from dotenv import load_dotenv
    load_dotenv()
    
    # Check keywords
    search_keywords = os.getenv("SEARCH_KEYWORDS", "")
    critical_keywords = os.getenv("CRITICAL_KEYWORDS", "")
    
    if not search_keywords:
        print("⚠️ WARNING: SEARCH_KEYWORDS is empty in .env!")
        print("   Add: SEARCH_KEYWORDS=gacor77,wd88,slot88")
    else:
        keywords_list = [k.strip() for k in search_keywords.split(",") if k.strip()]
        print(f"✅ Found {len(keywords_list)} search keywords:")
        for kw in keywords_list[:5]:  # Show first 5
            print(f"   - {kw}")
        if len(keywords_list) > 5:
            print(f"   ... and {len(keywords_list) - 5} more")
    
    if not critical_keywords:
        print("⚠️ WARNING: CRITICAL_KEYWORDS is empty in .env!")
    else:
        print(f"✅ Critical keywords configured")
        
except Exception as e:
    print(f"⚠️ .env error: {e}")
    print("   Make sure .env file exists in project root")

# Test 3: Check ChromeDriver
print("\n[TEST 3] Testing ChromeDriver setup...")
try:
    chrome_options = Options()
    chrome_options.add_argument('--headless=new')
    chrome_options.add_argument('--disable-gpu')
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    chrome_options.add_argument('--log-level=3')
    
    print("   Installing/checking ChromeDriver...")
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )
    
    print("✅ ChromeDriver works!")
    
    # Test 4: Test Google access
    print("\n[TEST 4] Testing Google access...")
    driver.get("https://www.google.com")
    time.sleep(2)
    
    page_source = driver.page_source.lower()
    
    if "google" in page_source or "search" in page_source:
        print("✅ Can access Google!")
    else:
        print("⚠️ Google page loaded but content unexpected")
        print(f"   Page title: {driver.title}")
    
    # Test 5: Test Google search
    print("\n[TEST 5] Testing Google search...")
    test_keyword = "gacor77"
    search_url = f"https://www.google.com/search?q={test_keyword}&num=10"
    
    driver.get(search_url)
    time.sleep(3)
    
    page_source = driver.page_source
    
    # Check if blocked
    if "unusual traffic" in page_source.lower() or "captcha" in page_source.lower():
        print("❌ Google is blocking requests (CAPTCHA/rate limit)")
        print("   Solutions:")
        print("   1. Wait a few minutes and try again")
        print("   2. Use a VPN or different IP")
        print("   3. Implement proxy rotation")
    else:
        print("✅ Google search successful!")
        
        # Try to find search results
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(page_source, 'html.parser')
        
        # Try multiple selectors
        selectors = [
            ('div.g', 'Standard results'),
            ('div[data-sokoban-container]', 'Sokoban container'),
            ('div.Gx5Zad', 'Alternative 1'),
            ('div[jscontroller]', 'JS controller'),
        ]
        
        print("\n   Testing selectors:")
        for selector, desc in selectors:
            results = soup.select(selector)
            print(f"   - {desc} ({selector}): {len(results)} found")
        
        # Check for any links
        all_links = soup.find_all('a', href=True)
        search_result_links = [
            a for a in all_links 
            if '/url?q=' in str(a.get('href', '')) or 'http' in str(a.get('href', ''))
        ]
        print(f"\n   Total links found: {len(all_links)}")
        print(f"   Potential search result links: {len(search_result_links)}")
        
        if search_result_links:
            print("\n   Sample URLs found:")
            for link in search_result_links[:3]:
                href = link.get('href', '')
                if '/url?q=' in href:
                    # Extract real URL
                    url_start = href.find('/url?q=') + 7
                    url_end = href.find('&', url_start)
                    real_url = href[url_start:url_end] if url_end > 0 else href[url_start:]
                    print(f"   - {real_url}")
    
    driver.quit()
    print("\n✅ Driver closed successfully")
    
except Exception as e:
    print(f"❌ ChromeDriver error: {e}")
    import traceback
    traceback.print_exc()
    print("\n   Possible solutions:")
    print("   1. Install Chrome browser")
    print("   2. Run: pip install --upgrade selenium webdriver-manager")
    print("   3. Check internet connection")

# Test 6: Quick keyword file test
print("\n[TEST 6] Creating test keyword file...")
try:
    test_keywords = ['gacor77', 'wd88', 'slot88']
    with open('test_keywords.txt', 'w', encoding='utf-8') as f:
        for kw in test_keywords:
            f.write(kw + '\n')
    print("✅ Test keyword file created: test_keywords.txt")
    print(f"   Contains: {', '.join(test_keywords)}")
except Exception as e:
    print(f"⚠️ Could not create test file: {e}")

print("\n" + "="*70)
print("🎯 DIAGNOSTIC COMPLETE!")
print("="*70)
print("\nNext steps:")
print("1. Fix any ❌ errors above")
print("2. If Google is blocking, wait or use VPN")
print("3. Run the full GESE engine test")
print("\nRun engine test with:")
print("   python gese_engine.py")
print("="*70)

import time
