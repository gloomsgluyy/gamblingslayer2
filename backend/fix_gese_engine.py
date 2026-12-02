#!/usr/bin/env python3
"""
GESE ENGINE QUICK FIX - IMPROVED GOOGLE SCRAPING
Adds multiple fallback strategies for reliable scraping
"""

import os
import shutil
from datetime import datetime

print("="*70)
print("🔧 GESE ENGINE QUICK FIX")
print("="*70)

# Backup original file
backup_file = f"gese_engine_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.py"

print("\n[1] Creating backup...")
try:
    if os.path.exists('gese_engine.py'):
        shutil.copy2('gese_engine.py', backup_file)
        print(f"   ✅ Backup saved: {backup_file}")
    else:
        print("   ⚠️ Original file not found, will create new one")
except Exception as e:
    print(f"   ⚠️ Backup failed: {e}")

print("\n[2] Analyzing issues...")
issues_found = [
    "❌ Google scraping may fail due to selector changes",
    "❌ No fallback strategies for blocked requests", 
    "❌ Single strategy might not work consistently"
]

for issue in issues_found:
    print(f"   {issue}")

print("\n[3] Proposed fixes:")
fixes = [
    "✅ Add multiple scraping strategies (3 methods)",
    "✅ Implement selector fallback",
    "✅ Better URL extraction from Google links",
    "✅ Improved anti-detection measures",
    "✅ Indonesian language preference",
    "✅ Debug output for troubleshooting"
]

for fix in fixes:
    print(f"   {fix}")

print("\n[4] Key improvements to add to scrape_google_search():")

improvement_code = '''
def scrape_google_search(self, keyword: str, max_results: int = 10) -> List[Dict]:
    """
    IMPROVED: Multi-strategy Google scraping with fallbacks
    """
    print(f"\\n{'='*60}")
    print(f"🔍 Searching Google: {keyword}")
    
    search_url = f"https://www.google.com/search?q={quote_plus(keyword)}&num={max_results}&hl=id"
    
    try:
        self.driver.get(search_url)
        time.sleep(3)  # Wait for page load
        
        # Check if blocked
        page_source = self.driver.page_source.lower()
        if 'unusual traffic' in page_source or 'captcha' in page_source:
            print("⚠️ Google CAPTCHA detected! Skipping this keyword.")
            return []
        
        # Try Strategy 1: Standard div.g
        results = self._strategy_standard_divg(keyword, max_results)
        if len(results) > 0:
            print(f"✅ Strategy 1 success: {len(results)} results")
            return results
        
        # Try Strategy 2: H3-based extraction
        print("   Strategy 1 failed, trying Strategy 2...")
        results = self._strategy_h3_based(keyword, max_results)
        if len(results) > 0:
            print(f"✅ Strategy 2 success: {len(results)} results")
            return results
        
        # Try Strategy 3: Link-based extraction
        print("   Strategy 2 failed, trying Strategy 3...")
        results = self._strategy_link_based(keyword, max_results)
        if len(results) > 0:
            print(f"✅ Strategy 3 success: {len(results)} results")
            return results
        
        print("❌ All strategies failed for this keyword")
        return []
        
    except Exception as e:
        print(f"❌ Error scraping {keyword}: {e}")
        return []

def _extract_real_url(self, href: str) -> str:
    """Extract real URL from Google redirect"""
    if not href:
        return None
    
    # Direct URL
    if href.startswith('http') and 'google' not in href:
        return href
    
    # /url?q= format
    if '/url?q=' in href:
        try:
            from urllib.parse import urlparse, parse_qs
            parsed = urlparse(href)
            params = parse_qs(parsed.query)
            if 'q' in params:
                return params['q'][0]
        except:
            pass
    
    return None

def _strategy_standard_divg(self, keyword: str, max_results: int) -> List[Dict]:
    """Strategy 1: Standard div.g selector"""
    from bs4 import BeautifulSoup
    results = []
    
    soup = BeautifulSoup(self.driver.page_source, 'html.parser')
    search_divs = soup.select('div.g')
    
    for div in search_divs[:max_results]:
        try:
            link_elem = div.find('a', href=True)
            if not link_elem:
                continue
            
            url = self._extract_real_url(link_elem['href'])
            if not url:
                continue
            
            title_elem = div.find('h3')
            title = title_elem.get_text() if title_elem else ''
            
            snippet_elem = div.find(['div', 'span'], class_=lambda x: x and any(
                c in str(x) for c in ['VwiC3b', 'aCOpRe', 'yXK7lf', 's3v9rd']
            ))
            snippet = snippet_elem.get_text() if snippet_elem else ''
            
            if url and title:
                results.append({
                    'title': title.strip(),
                    'url': url,
                    'snippet': snippet.strip()
                })
        except:
            continue
    
    return results

def _strategy_h3_based(self, keyword: str, max_results: int) -> List[Dict]:
    """Strategy 2: H3-based extraction"""
    from bs4 import BeautifulSoup
    results = []
    
    soup = BeautifulSoup(self.driver.page_source, 'html.parser')
    h3_elements = soup.find_all('h3')
    
    for h3 in h3_elements[:max_results]:
        try:
            link_elem = h3.find_parent('a', href=True)
            if not link_elem:
                continue
            
            url = self._extract_real_url(link_elem['href'])
            if not url:
                continue
            
            title = h3.get_text().strip()
            
            parent_div = h3.find_parent('div')
            snippet = ''
            if parent_div:
                snippet_elem = parent_div.find(['div', 'span'], class_=lambda x: x and any(
                    c in str(x) for c in ['VwiC3b', 'aCOpRe', 'yXK7lf', 's3v9rd']
                ))
                if snippet_elem:
                    snippet = snippet_elem.get_text().strip()
            
            if url and title:
                results.append({
                    'title': title,
                    'url': url,
                    'snippet': snippet
                })
        except:
            continue
    
    return results

def _strategy_link_based(self, keyword: str, max_results: int) -> List[Dict]:
    """Strategy 3: Link-based extraction"""
    from bs4 import BeautifulSoup
    results = []
    
    soup = BeautifulSoup(self.driver.page_source, 'html.parser')
    all_links = soup.find_all('a', href=True)
    seen_urls = set()
    
    for link in all_links:
        try:
            url = self._extract_real_url(link['href'])
            
            if not url or 'google' in url or url in seen_urls:
                continue
            
            if not url.startswith('http'):
                continue
            
            seen_urls.add(url)
            
            h3 = link.find('h3')
            title = h3.get_text() if h3 else link.get_text()
            
            snippet = ''
            parent = link.find_parent('div')
            if parent:
                for desc in parent.find_all(['div', 'span'], class_=lambda x: x and any(
                    c in str(x) for c in ['VwiC3b', 'aCOpRe', 's3v9rd']
                )):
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
        except:
            continue
    
    return results
'''

print(improvement_code)

print("\n" + "="*70)
print("🎯 MANUAL STEPS TO FIX:")
print("="*70)
print("""
1. Open gese_engine.py in your editor

2. Find the scrape_google_search() method (around line 230)

3. Replace the ENTIRE method with the improved version above

4. Add these 4 new helper methods after scrape_google_search():
   - _extract_real_url()
   - _strategy_standard_divg()
   - _strategy_h3_based()
   - _strategy_link_based()

5. Also update create_driver() to add Indonesian language:
   
   chrome_options.add_argument('--lang=id-ID')
   chrome_options.add_experimental_option('prefs', {
       'intl.accept_languages': 'id,en-US,en'
   })

6. Save the file

7. Test with: python gese_engine.py
""")

print("\n📝 OR use the automated scripts:")
print("   python test_gese_diagnostic.py    # Check system")
print("   python test_scraping_improved.py  # Test new methods")

print("\n" + "="*70)
print("💡 TIP: The improved version has 3 fallback strategies")
print("   If one fails, it automatically tries the next one!")
print("="*70)
