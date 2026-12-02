#!/usr/bin/env python3
"""
IMPROVED GOOGLE SCRAPING TEST
Multiple strategies with fallback options
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time
from urllib.parse import quote_plus, urlparse, parse_qs
import json

def create_stealthy_driver():
    """Create driver that's harder to detect"""
    chrome_options = Options()
    
    # Headless but stealthy
    chrome_options.add_argument('--headless=new')
    chrome_options.add_argument('--disable-blink-features=AutomationControlled')
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    # Anti-detection
    chrome_options.add_argument('--disable-gpu')
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    chrome_options.add_argument('--window-size=1920,1080')
    chrome_options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
    chrome_options.add_argument('--disable-notifications')
    chrome_options.add_argument('--disable-popup-blocking')
    chrome_options.add_argument('--log-level=3')
    
    # Language
    chrome_options.add_argument('--lang=id-ID')
    chrome_options.add_experimental_option('prefs', {'intl.accept_languages': 'id,en-US,en'})
    
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )
    
    # Execute stealth JavaScript
    driver.execute_cdp_cmd('Network.setUserAgentOverride', {
        "userAgent": 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    })
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    
    driver.set_page_load_timeout(30)
    
    return driver

def extract_url_from_google_link(href):
    """Extract real URL from Google redirect link"""
    if not href:
        return None
    
    # Direct URL
    if href.startswith('http') and not 'google' in href:
        return href
    
    # /url?q= format
    if '/url?q=' in href:
        try:
            parsed = urlparse(href)
            params = parse_qs(parsed.query)
            if 'q' in params:
                return params['q'][0]
        except:
            pass
    
    return None

def scrape_google_strategy_1(driver, keyword, max_results=10):
    """Strategy 1: Standard div.g selector"""
    print(f"\n[Strategy 1] Standard selectors for: {keyword}")
    
    search_url = f"https://www.google.com/search?q={quote_plus(keyword)}&num={max_results}&hl=id"
    driver.get(search_url)
    time.sleep(3)
    
    results = []
    soup = BeautifulSoup(driver.page_source, 'html.parser')
    
    # Try div.g
    search_divs = soup.select('div.g')
    print(f"   Found {len(search_divs)} div.g elements")
    
    for div in search_divs[:max_results]:
        try:
            # Get link
            link_elem = div.find('a', href=True)
            if not link_elem:
                continue
            
            url = extract_url_from_google_link(link_elem['href'])
            if not url:
                continue
            
            # Get title
            title_elem = div.find('h3')
            title = title_elem.get_text() if title_elem else ''
            
            # Get snippet
            snippet_elem = div.find(['div', 'span'], class_=lambda x: x and ('VwiC3b' in x or 'aCOpRe' in x or 'yXK7lf' in x))
            snippet = snippet_elem.get_text() if snippet_elem else ''
            
            if url and title:
                results.append({
                    'title': title.strip(),
                    'url': url,
                    'snippet': snippet.strip()
                })
        except Exception as e:
            continue
    
    print(f"   ✅ Extracted {len(results)} results")
    return results

def scrape_google_strategy_2(driver, keyword, max_results=10):
    """Strategy 2: Alternative selectors"""
    print(f"\n[Strategy 2] Alternative selectors for: {keyword}")
    
    search_url = f"https://www.google.com/search?q={quote_plus(keyword)}&num={max_results}&hl=id"
    driver.get(search_url)
    time.sleep(3)
    
    results = []
    soup = BeautifulSoup(driver.page_source, 'html.parser')
    
    # Try all h3 elements with links
    h3_elements = soup.find_all('h3')
    print(f"   Found {len(h3_elements)} h3 elements")
    
    for h3 in h3_elements[:max_results]:
        try:
            # Find parent link
            link_elem = h3.find_parent('a', href=True)
            if not link_elem:
                continue
            
            url = extract_url_from_google_link(link_elem['href'])
            if not url:
                continue
            
            title = h3.get_text().strip()
            
            # Find snippet in parent structure
            parent_div = h3.find_parent('div', class_='g') or h3.find_parent('div')
            snippet = ''
            if parent_div:
                snippet_elem = parent_div.find(['div', 'span'], class_=lambda x: x and any(c in str(x) for c in ['VwiC3b', 'aCOpRe', 'yXK7lf', 's3v9rd']))
                if snippet_elem:
                    snippet = snippet_elem.get_text().strip()
            
            if url and title:
                results.append({
                    'title': title,
                    'url': url,
                    'snippet': snippet
                })
        except Exception as e:
            continue
    
    print(f"   ✅ Extracted {len(results)} results")
    return results

def scrape_google_strategy_3(driver, keyword, max_results=10):
    """Strategy 3: Link-based extraction"""
    print(f"\n[Strategy 3] Link-based extraction for: {keyword}")
    
    search_url = f"https://www.google.com/search?q={quote_plus(keyword)}&num={max_results}&hl=id"
    driver.get(search_url)
    time.sleep(3)
    
    results = []
    soup = BeautifulSoup(driver.page_source, 'html.parser')
    
    # Find all links that look like search results
    all_links = soup.find_all('a', href=True)
    print(f"   Found {len(all_links)} total links")
    
    seen_urls = set()
    
    for link in all_links:
        try:
            url = extract_url_from_google_link(link['href'])
            
            # Filter out Google's own links
            if not url or 'google' in url or url in seen_urls:
                continue
            
            # Must be real website
            if not url.startswith('http'):
                continue
            
            seen_urls.add(url)
            
            # Try to get title from nearby h3 or link text
            h3 = link.find('h3')
            title = h3.get_text() if h3 else link.get_text()
            
            # Get snippet from parent
            snippet = ''
            parent = link.find_parent('div')
            if parent:
                for desc in parent.find_all(['div', 'span'], class_=lambda x: x and any(c in str(x) for c in ['VwiC3b', 'aCOpRe', 's3v9rd'])):
                    snippet = desc.get_text().strip()
                    if snippet:
                        break
            
            if url and title.strip():
                results.append({
                    'title': title.strip(),
                    'url': url,
                    'snippet': snippet
                })
            
            if len(results) >= max_results:
                break
        except Exception as e:
            continue
    
    print(f"   ✅ Extracted {len(results)} results")
    return results

def main():
    print("="*70)
    print("🔍 IMPROVED GOOGLE SCRAPING TEST")
    print("="*70)
    
    # Test keywords
    test_keywords = ['gacor77', 'slot88 gacor', 'wd88 login']
    
    driver = create_stealthy_driver()
    
    try:
        # Test all strategies
        for keyword in test_keywords:
            print(f"\n{'='*70}")
            print(f"Testing keyword: {keyword}")
            print('='*70)
            
            # Try strategy 1
            results_1 = scrape_google_strategy_1(driver, keyword, max_results=5)
            
            # If failed, try strategy 2
            if len(results_1) == 0:
                print("   Strategy 1 failed, trying Strategy 2...")
                results_2 = scrape_google_strategy_2(driver, keyword, max_results=5)
                results = results_2
            else:
                results = results_1
            
            # If still failed, try strategy 3
            if len(results) == 0:
                print("   Strategy 2 failed, trying Strategy 3...")
                results_3 = scrape_google_strategy_3(driver, keyword, max_results=5)
                results = results_3
            
            # Display results
            if len(results) > 0:
                print(f"\n✅ SUCCESS! Found {len(results)} results:")
                for idx, result in enumerate(results, 1):
                    print(f"\n   {idx}. {result['title']}")
                    print(f"      URL: {result['url']}")
                    if result['snippet']:
                        print(f"      Snippet: {result['snippet'][:100]}...")
            else:
                print("\n❌ All strategies failed!")
                print("   Possible causes:")
                print("   1. Google is blocking requests (CAPTCHA)")
                print("   2. Network connectivity issues")
                print("   3. Google has changed HTML structure")
                
                # Save page source for debugging
                with open(f'debug_page_{keyword.replace(" ", "_")}.html', 'w', encoding='utf-8') as f:
                    f.write(driver.page_source)
                print(f"   📄 Page source saved to: debug_page_{keyword.replace(' ', '_')}.html")
            
            time.sleep(2)  # Delay between searches
        
        print("\n" + "="*70)
        print("✅ TEST COMPLETE!")
        print("="*70)
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
    finally:
        driver.quit()
        print("\n👋 Driver closed")

if __name__ == "__main__":
    main()
