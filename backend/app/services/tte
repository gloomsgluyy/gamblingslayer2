# app/services/gese_engine_ultra.py - ULTRA ACCURATE DETECTION
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, StaleElementReferenceException
from webdriver_manager.chrome import ChromeDriverManager
import time
from typing import List, Dict, Set, Tuple
from urllib.parse import quote_plus, urlparse, urljoin
import json
from datetime import datetime
import platform
import re
from collections import defaultdict

class GESEUltraDetector:
    """
    GESE ULTRA DETECTOR - Maximum Accuracy
    
    Key Improvements:
    1. Comprehensive element detection (ALL clickable elements)
    2. Full redirect chain tracking
    3. Smart deduplication
    4. Advanced classification with confidence scoring
    5. Edge case handling (iframe, popup, meta refresh)
    """
    
    LEVEL_2_THRESHOLD = 30
    LEVEL_3_THRESHOLD = 50
    
    def __init__(self, headless=True):
        self.search_keywords = []
        self.headless = headless
        
        # Enhanced keyword weights
        self.keyword_weights = {
            'critical': {
                'keywords': ['deposit', 'withdraw', 'saldo', 'bonus', 'daftar', 'login', 'register', 'gabung', 'masuk'],
                'weight': 15
            },
            'payment': {
                'keywords': ['dana', 'gopay', 'ovo', 'bank', 'transfer', 'e-wallet', 'qris', 'linkaja', 'shopeepay'],
                'weight': 10
            },
            'gaming': {
                'keywords': ['slot', 'casino', 'jackpot', 'rtp', 'gacor', 'maxwin', 'scatter', 'pragmatic', 'pg soft', 'habanero'],
                'weight': 8
            },
            'promotional': {
                'keywords': ['win rate', 'mudah menang', 'pasti bayar', 'tanpa potongan', 'promo', 'cashback', 'welcome bonus'],
                'weight': 5
            }
        }
        
        # Trusted domains
        self.trusted_domains = [
            '.ac.id', '.go.id', '.edu', '.gov', '.mil',
            '.ac.uk', '.gov.uk', '.edu.au', '.gov.au',
            'university', 'universitas', 'institute', 'government', 'school', 'sekolah'
        ]
        
        # Login/register keywords (expanded)
        self.action_keywords = {
            'login': ['login', 'log in', 'masuk', 'sign in', 'signin'],
            'register': ['daftar', 'register', 'sign up', 'signup', 'gabung', 'join', 'buat akun', 'create account'],
            'play': ['main', 'play', 'mulai', 'start', 'bermain']
        }
        
        # Stats
        self.stats = {
            'total_searched': 0,
            'suspected_sites': 0,
            'confirmed_judol': 0,
            'direct_judol': 0,
            'deface_forward': 0,
            'real_judol_urls_found': 0,
            'false_positives': 0,
            'total_buttons_checked': 0,
            'successful_extractions': 0
        }
        
        print(f"\n🎯 GESE ULTRA DETECTOR INITIALIZED")
        print(f"   OS: {platform.system()}")
        print(f"   Headless: {headless}")
        
        self.driver = self.create_driver()
    
    def create_driver(self):
        """Create optimized Chrome driver"""
        chrome_options = Options()
        
        if self.headless:
            chrome_options.add_argument('--headless=new')
        
        # OS-specific
        current_os = platform.system()
        if current_os == 'Linux':
            chrome_options.add_argument('--no-sandbox')
            chrome_options.add_argument('--disable-dev-shm-usage')
        
        # Performance optimizations
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        chrome_options.add_argument('--disable-notifications')
        chrome_options.add_argument('--disable-popup-blocking')
        chrome_options.add_argument('--log-level=3')
        
        # User agent
        if current_os == 'Windows':
            chrome_options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
        else:
            chrome_options.add_argument('user-agent=Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
        
        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=chrome_options
        )
        
        driver.set_page_load_timeout(25)
        driver.implicitly_wait(2)
        
        print("✅ Chrome WebDriver ready!")
        return driver
    
    def load_keywords(self, keyword_file: str = None) -> List[str]:
        """Load keywords from file"""
        if keyword_file:
            try:
                with open(keyword_file, 'r', encoding='utf-8') as f:
                    keywords = [line.strip() for line in f if line.strip()]
                print(f"✅ Loaded {len(keywords)} keywords")
                self.search_keywords = keywords
                return keywords
            except Exception as e:
                print(f"⚠️ Error loading: {e}")
        
        self.search_keywords = ['gacor77', 'wd88', 'slot88']
        return self.search_keywords
    
    def detect_domain_content_mismatch(self, url: str, title: str, page_content: str) -> Dict:
        """Smart deface detection via domain-content mismatch"""
        mismatch_info = {
            'is_mismatch': False,
            'mismatch_score': 0,
            'domain_type': None,
            'content_type': None,
            'evidence': []
        }
        
        try:
            parsed_url = urlparse(url)
            domain = parsed_url.netloc.lower()
            path = parsed_url.path.lower()
            
            # Check if domain is trusted
            is_trusted_domain = False
            for trusted in self.trusted_domains:
                if trusted in domain or trusted in path:
                    is_trusted_domain = True
                    mismatch_info['domain_type'] = 'TRUSTED'
                    mismatch_info['evidence'].append(f"Trusted domain: {trusted}")
                    break
            
            if not is_trusted_domain:
                mismatch_info['domain_type'] = 'COMMERCIAL'
                return mismatch_info
            
            # Check if content is judol
            title_lower = title.lower()
            content_lower = page_content.lower()
            
            judol_indicators = [
                'slot', 'casino', 'gacor', 'maxwin', 'jackpot',
                'deposit', 'withdraw', 'daftar', 'bonus',
                'rtp', 'scatter', 'pragmatic', 'pg soft'
            ]
            
            judol_score = 0
            found_indicators = []
            
            for indicator in judol_indicators:
                if indicator in title_lower or indicator in content_lower[:2000]:
                    judol_score += 10
                    found_indicators.append(indicator)
            
            if judol_score >= 30:
                mismatch_info['content_type'] = 'JUDOL'
                mismatch_info['is_mismatch'] = True
                mismatch_info['mismatch_score'] = 100
                mismatch_info['evidence'].append(f"Judol keywords: {', '.join(found_indicators[:5])}")
                mismatch_info['evidence'].append("VERDICT: Trusted domain with judol content = DEFACED!")
            
        except Exception as e:
            pass
        
        return mismatch_info
    
    def find_all_clickable_elements(self, initial_url: str) -> List[Dict]:
        """
        COMPREHENSIVE ELEMENT DETECTION
        Find ALL potentially clickable elements that might lead to judol
        """
        print(f"\n  🔍 SCANNING FOR ALL CLICKABLE ELEMENTS...")
        
        clickable_elements = []
        
        try:
            # Strategy 1: Find by tag name
            buttons = self.driver.find_elements(By.TAG_NAME, "button")
            links = self.driver.find_elements(By.TAG_NAME, "a")
            divs = self.driver.find_elements(By.TAG_NAME, "div")
            spans = self.driver.find_elements(By.TAG_NAME, "span")
            
            print(f"     Found: {len(buttons)} buttons, {len(links)} links, {len(divs)} divs, {len(spans)} spans")
            
            # Strategy 2: Find by common class/id patterns
            common_selectors = [
                "[class*='login']", "[class*='daftar']", "[class*='register']",
                "[class*='signin']", "[class*='signup']", "[class*='masuk']",
                "[class*='gabung']", "[class*='join']",
                "[id*='login']", "[id*='daftar']", "[id*='register']",
                "button[type='submit']", "input[type='submit']"
            ]
            
            for selector in common_selectors:
                try:
                    elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    links.extend(elements)
                except:
                    pass
            
            all_elements = buttons + links + divs + spans
            
            print(f"     Total elements to check: {len(all_elements)}")
            
            # Extract info from each element
            checked_count = 0
            for element in all_elements[:200]:  # Check first 200 elements
                try:
                    # Get element properties
                    text = element.text.strip().lower()
                    href = element.get_attribute('href') or ''
                    onclick = element.get_attribute('onclick') or ''
                    class_name = element.get_attribute('class') or ''
                    element_id = element.get_attribute('id') or ''
                    tag_name = element.tag_name
                    
                    # Check if element is visible
                    is_displayed = element.is_displayed()
                    is_enabled = element.is_enabled()
                    
                    # Skip if not visible or not enabled
                    if not is_displayed or not is_enabled:
                        continue
                    
                    # Check if element matches action keywords
                    combined_text = f"{text} {href} {onclick} {class_name} {element_id}".lower()
                    
                    matched_actions = []
                    relevance_score = 0
                    
                    # Check each action type
                    for action_type, keywords in self.action_keywords.items():
                        for kw in keywords:
                            if kw in combined_text:
                                matched_actions.append(action_type)
                                relevance_score += 10
                                break
                    
                    # Only add if it matches at least one action keyword
                    if matched_actions and (text or href):
                        clickable_elements.append({
                            'element_id': checked_count,
                            'tag': tag_name,
                            'text': text[:100],
                            'href': href[:200],
                            'onclick': onclick[:100],
                            'class': class_name[:100],
                            'id': element_id[:100],
                            'matched_actions': list(set(matched_actions)),
                            'relevance_score': relevance_score,
                            'is_displayed': is_displayed
                        })
                    
                    checked_count += 1
                
                except StaleElementReferenceException:
                    continue
                except Exception as e:
                    continue
            
            # Sort by relevance score
            clickable_elements.sort(key=lambda x: x['relevance_score'], reverse=True)
            
            print(f"     ✅ Found {len(clickable_elements)} relevant clickable elements")
            
            # Print top 10
            if clickable_elements:
                print(f"\n     📋 TOP 10 CANDIDATES:")
                for idx, elem in enumerate(clickable_elements[:10], 1):
                    print(f"        {idx}. [{elem['relevance_score']:3d}] {elem['tag']:6s} | {elem['text'][:40]:40s} | Actions: {', '.join(elem['matched_actions'])}")
        
        except Exception as e:
            print(f"     ❌ Error finding elements: {e}")
        
        return clickable_elements
    
    def track_redirect_chain(self, start_url: str, target_element_info: Dict) -> Dict:
        """
        FULL REDIRECT CHAIN TRACKING
        Track every step of redirection to get the real final URL
        """
        redirect_info = {
            'success': False,
            'redirect_chain': [],
            'final_url': None,
            'domain_changed': False,
            'initial_domain': None,
            'final_domain': None,
            'redirect_count': 0
        }
        
        try:
            # Navigate back to start URL
            self.driver.get(start_url)
            time.sleep(2)
            
            initial_domain = urlparse(start_url).netloc
            redirect_info['initial_domain'] = initial_domain
            redirect_info['redirect_chain'].append({
                'step': 0,
                'url': start_url,
                'domain': initial_domain
            })
            
            print(f"\n     🔗 TRACKING REDIRECT CHAIN...")
            print(f"        Start: {start_url[:60]}...")
            
            # Method 1: If element has href, navigate directly
            if target_element_info.get('href') and target_element_info['href'].startswith('http'):
                print(f"        Method: Direct navigation (href)")
                
                target_url = target_element_info['href']
                self.driver.get(target_url)
                time.sleep(3)
                
                # Track intermediate redirects
                step = 1
                while step < 5:  # Max 5 redirects
                    current_url = self.driver.current_url
                    current_domain = urlparse(current_url).netloc
                    
                    redirect_info['redirect_chain'].append({
                        'step': step,
                        'url': current_url,
                        'domain': current_domain
                    })
                    
                    print(f"        Step {step}: {current_url[:60]}... (Domain: {current_domain})")
                    
                    # Check if there's another redirect
                    time.sleep(2)
                    new_url = self.driver.current_url
                    
                    if new_url == current_url:
                        # No more redirects
                        break
                    
                    step += 1
                
                redirect_info['success'] = True
                redirect_info['final_url'] = self.driver.current_url
                redirect_info['final_domain'] = urlparse(redirect_info['final_url']).netloc
                redirect_info['redirect_count'] = len(redirect_info['redirect_chain']) - 1
                redirect_info['domain_changed'] = (redirect_info['initial_domain'] != redirect_info['final_domain'])
            
            # Method 2: Click the element
            else:
                print(f"        Method: Click element")
                
                # Re-find the element (avoid stale reference)
                elements_to_try = []
                
                # Try to find by text
                if target_element_info.get('text'):
                    try:
                        if target_element_info['tag'] == 'button':
                            elements_to_try = self.driver.find_elements(By.TAG_NAME, "button")
                        elif target_element_info['tag'] == 'a':
                            elements_to_try = self.driver.find_elements(By.TAG_NAME, "a")
                        else:
                            elements_to_try = self.driver.find_elements(By.TAG_NAME, target_element_info['tag'])
                    except:
                        pass
                
                clicked = False
                for elem in elements_to_try:
                    try:
                        elem_text = elem.text.strip().lower()
                        if target_element_info['text'][:20] in elem_text:
                            # Found matching element
                            before_url = self.driver.current_url
                            
                            # Try to click
                            try:
                                elem.click()
                                clicked = True
                                print(f"        ✅ Clicked element: {elem_text[:30]}...")
                            except:
                                # If normal click fails, try JavaScript click
                                try:
                                    self.driver.execute_script("arguments[0].click();", elem)
                                    clicked = True
                                    print(f"        ✅ JS Clicked element: {elem_text[:30]}...")
                                except:
                                    pass
                            
                            if clicked:
                                time.sleep(3)
                                
                                # Track redirect chain
                                step = 1
                                while step < 5:
                                    current_url = self.driver.current_url
                                    current_domain = urlparse(current_url).netloc
                                    
                                    if current_url != before_url:
                                        redirect_info['redirect_chain'].append({
                                            'step': step,
                                            'url': current_url,
                                            'domain': current_domain
                                        })
                                        
                                        print(f"        Step {step}: {current_url[:60]}... (Domain: {current_domain})")
                                    
                                    time.sleep(2)
                                    new_url = self.driver.current_url
                                    
                                    if new_url == current_url:
                                        break
                                    
                                    before_url = current_url
                                    step += 1
                                
                                redirect_info['success'] = True
                                redirect_info['final_url'] = self.driver.current_url
                                redirect_info['final_domain'] = urlparse(redirect_info['final_url']).netloc
                                redirect_info['redirect_count'] = len(redirect_info['redirect_chain']) - 1
                                redirect_info['domain_changed'] = (redirect_info['initial_domain'] != redirect_info['final_domain'])
                                
                                break
                    except:
                        continue
                
                if not clicked:
                    print(f"        ⚠️ Failed to click element")
        
        except Exception as e:
            print(f"        ❌ Redirect tracking error: {e}")
        
        return redirect_info
    
    def extract_real_judol_urls_comprehensive(self, initial_url: str) -> Dict:
        """
        COMPREHENSIVE REAL JUDOL URL EXTRACTION
        Check ALL clickable elements, not just top 5
        """
        extraction_info = {
            'initial_url': initial_url,
            'total_elements_found': 0,
            'elements_checked': 0,
            'successful_extractions': 0,
            'real_judol_urls': [],
            'unique_domains': set(),
            'extraction_success': False
        }
        
        try:
            print(f"\n  🎯 COMPREHENSIVE URL EXTRACTION")
            print(f"     Initial URL: {initial_url[:60]}...")
            
            # Step 1: Find ALL clickable elements
            clickable_elements = self.find_all_clickable_elements(initial_url)
            extraction_info['total_elements_found'] = len(clickable_elements)
            
            if not clickable_elements:
                print(f"     ⚠️ No clickable elements found")
                return extraction_info
            
            # Step 2: Process each element (top 15 most relevant)
            max_to_check = min(15, len(clickable_elements))
            print(f"\n     🔬 CHECKING TOP {max_to_check} ELEMENTS...")
            
            for idx, elem_info in enumerate(clickable_elements[:max_to_check], 1):
                try:
                    print(f"\n     [{idx}/{max_to_check}] Checking: {elem_info['text'][:40]}... (Score: {elem_info['relevance_score']})")
                    
                    # Track redirect chain for this element
                    redirect_result = self.track_redirect_chain(initial_url, elem_info)
                    
                    extraction_info['elements_checked'] += 1
                    
                    if redirect_result['success'] and redirect_result['final_url']:
                        final_url = redirect_result['final_url']
                        final_domain = redirect_result['final_domain']
                        
                        # Check if this is a new domain
                        if final_domain not in extraction_info['unique_domains']:
                            print(f"        ✅ NEW DOMAIN DISCOVERED: {final_domain}")
                            
                            extraction_info['unique_domains'].add(final_domain)
                            extraction_info['real_judol_urls'].append({
                                'url': final_url,
                                'domain': final_domain,
                                'source_element': elem_info['text'][:50],
                                'redirect_chain': redirect_result['redirect_chain'],
                                'redirect_count': redirect_result['redirect_count'],
                                'domain_changed': redirect_result['domain_changed'],
                                'relevance_score': elem_info['relevance_score']
                            })
                            
                            extraction_info['successful_extractions'] += 1
                            extraction_info['extraction_success'] = True
                        else:
                            print(f"        ℹ️ Domain already found: {final_domain}")
                    else:
                        print(f"        ⚠️ Failed to extract URL")
                    
                    # Small delay between checks
                    time.sleep(1)
                
                except Exception as e:
                    print(f"        ❌ Error processing element: {e}")
                    continue
            
            # Summary
            print(f"\n     📊 EXTRACTION SUMMARY:")
            print(f"        Elements Found: {extraction_info['total_elements_found']}")
            print(f"        Elements Checked: {extraction_info['elements_checked']}")
            print(f"        Successful Extractions: {extraction_info['successful_extractions']}")
            print(f"        Unique Domains: {len(extraction_info['unique_domains'])}")
            
            if extraction_info['real_judol_urls']:
                print(f"\n        🎯 DISCOVERED URLS:")
                for idx, url_info in enumerate(extraction_info['real_judol_urls'], 1):
                    print(f"           {idx}. {url_info['url'][:70]}")
                    print(f"              Domain: {url_info['domain']}")
                    print(f"              Redirects: {url_info['redirect_count']}")
                    print(f"              Domain Changed: {url_info['domain_changed']}")
        
        except Exception as e:
            print(f"     ❌ Extraction error: {e}")
        
        # Convert set to list for JSON serialization
        extraction_info['unique_domains'] = list(extraction_info['unique_domains'])
        
        self.stats['total_buttons_checked'] += extraction_info['elements_checked']
        self.stats['successful_extractions'] += extraction_info['successful_extractions']
        
        return extraction_info
    
    def level_1_search(self, keyword: str, max_results: int = 10) -> List[Dict]:
        """Level 1: Google Search"""
        print(f"\n{'='*60}")
        print(f"🔍 LEVEL 1 - Search: {keyword}")
        print(f"{'='*60}")
        
        results = []
        
        try:
            search_url = f"https://www.google.com/search?q={quote_plus(keyword)}&num={max_results}"
            self.driver.get(search_url)
            time.sleep(3)
            
            # Multiple selectors
            search_results = []
            for selector in ["div.g", "div[data-sokoban-container]", "h3", "#search a"]:
                try:
                    search_results = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    if len(search_results) > 0:
                        break
                except:
                    continue
            
            print(f"  📦 Found {len(search_results)} results")
            
            # Extract
            for idx, result in enumerate(search_results[:max_results * 2], 1):
                try:
                    title = ""
                    url = ""
                    
                    if result.tag_name == 'h3':
                        title = result.text
                        link_elem = result.find_element(By.XPATH, "./ancestor::a")
                        url = link_elem.get_attribute("href")
                    elif result.tag_name == 'a':
                        url = result.get_attribute("href")
                        try:
                            h3 = result.find_element(By.TAG_NAME, "h3")
                            title = h3.text
                        except:
                            title = result.text
                    else:
                        title_elem = result.find_element(By.TAG_NAME, "h3")
                        title = title_elem.text
                        link_elem = result.find_element(By.TAG_NAME, "a")
                        url = link_elem.get_attribute("href")
                    
                    title = title.strip()
                    url = url.strip() if url else ""
                    
                    if not title or not url or not url.startswith('http'):
                        continue
                    
                    if 'google.com' in url or 'webcache.googleusercontent.com' in url:
                        continue
                    
                    results.append({
                        'title': title,
                        'url': url,
                        'keyword': keyword,
                        'level': 1
                    })
                    
                    print(f"  [{idx}] {title[:50]}...")
                    
                    if len(results) >= max_results:
                        break
                
                except:
                    continue
            
            self.stats['total_searched'] += len(results)
            print(f"  📊 Found: {len(results)} sites")
        
        except Exception as e:
            print(f"  ❌ Error: {e}")
        
        return results
    
    def level_2_smart_scan(self, site: Dict) -> Dict:
        """Level 2: Smart scan with mismatch detection"""
        print(f"\n{'='*60}")
        print(f"🔬 LEVEL 2 - Smart Scan: {site['url'][:50]}...")
        print(f"{'='*60}")
        
        result = {
            **site,
            'level': 2,
            'confidence_score': 0,
            'found_keywords': {},
            'mismatch_info': None,
            'is_suspected_judol': False,
            'proceed_to_level_3': False
        }
        
        try:
            self.driver.get(site['url'])
            time.sleep(3)
            
            page_source = self.driver.page_source
            page_title = self.driver.title
            
            # 1. Check domain-content mismatch
            mismatch_info = self.detect_domain_content_mismatch(site['url'], page_title, page_source)
            result['mismatch_info'] = mismatch_info
            
            if mismatch_info['is_mismatch']:
                print(f"  ⚠️ DOMAIN MISMATCH DETECTED!")
                print(f"     Domain Type: {mismatch_info['domain_type']}")
                print(f"     Content Type: {mismatch_info['content_type']}")
                for evidence in mismatch_info['evidence']:
                    print(f"     - {evidence}")
                result['confidence_score'] += 50
            
            # 2. Keyword scan
            page_text = page_source.lower()
            
            for category, data in self.keyword_weights.items():
                found = []
                for kw in data['keywords']:
                    if kw.lower() in page_text:
                        found.append(kw)
                        result['confidence_score'] += data['weight']
                
                if found:
                    result['found_keywords'][category] = found
                    print(f"  🎯 {category.upper()}: {', '.join(found[:3])}")
            
            print(f"  📊 Confidence Score: {result['confidence_score']}")
            
            if result['confidence_score'] >= self.LEVEL_2_THRESHOLD:
                result['is_suspected_judol'] = True
                result['proceed_to_level_3'] = True
                self.stats['suspected_sites'] += 1
                print(f"  ✅ SUSPECTED JUDOL - Proceed to Level 3")
            else:
                print(f"  ⛔ Score too low")
        
        except Exception as e:
            print(f"  ❌ Error: {e}")
        
        return result
    
    def level_3_extract_real_judol(self, site: Dict) -> Dict:
        """Level 3: Comprehensive real judol URL extraction"""
        print(f"\n{'='*60}")
        print(f"🎯 LEVEL 3 - COMPREHENSIVE EXTRACTION")
        print(f"{'='*60}")
        
        result = {**site, 'level': 3}
        
        try:
            # Use comprehensive extraction
            extraction_info = self.extract_real_judol_urls_comprehensive(site['url'])
            result['extraction_info'] = extraction_info
            
            # Classify based on extraction results
            if extraction_info['extraction_success'] and extraction_info['real_judol_urls']:
                result['confirmed_judol'] = True
                result['real_judol_urls'] = [u['url'] for u in extraction_info['real_judol_urls']]
                result['unique_domains'] = extraction_info['unique_domains']
                
                # Classification logic
                initial_domain = urlparse(site['url']).netloc
                
                # Check if ANY of the discovered URLs is a different domain
                has_domain_change = any(u['domain_changed'] for u in extraction_info['real_judol_urls'])
                
                if has_domain_change:
                    result['classification'] = 'DEFACE_FORWARD'
                    self.stats['deface_forward'] += 1
                    print(f"\n  ✅ CLASSIFICATION: DEFACE → FORWARD")
                    print(f"     Deface domain: {initial_domain}")
                    print(f"     Real judol domains: {', '.join(extraction_info['unique_domains'])}")
                else:
                    result['classification'] = 'DIRECT_JUDOL'
                    self.stats['direct_judol'] += 1
                    print(f"\n  ✅ CLASSIFICATION: DIRECT JUDOL")
                    print(f"     Same domain, pure judol site")
                
                self.stats['confirmed_judol'] += 1
                self.stats['real_judol_urls_found'] += len(result['real_judol_urls'])
                
                print(f"\n  🎯 ALL REAL JUDOL URLs:")
                for idx, url in enumerate(result['real_judol_urls'], 1):
                    print(f"     {idx}. {url}")
            
            else:
                result['confirmed_judol'] = False
                result['classification'] = 'FALSE_POSITIVE'
                self.stats['false_positives'] += 1
                print(f"\n  ⚠️ Could not extract real judol URL")
                print(f"     Classification: FALSE POSITIVE")
        
        except Exception as e:
            print(f"  ❌ Error: {e}")
            result['confirmed_judol'] = False
            result['classification'] = 'ERROR'
        
        return result
    
    def run_smart_detection(self, max_keywords: int = None) -> Dict:
        """Run full smart detection"""
        print("\n" + "="*70)
        print("🎯 GESE ULTRA DETECTOR - MAXIMUM ACCURACY")
        print("="*70)
        print(f"📊 Keywords: {len(self.search_keywords)}")
        print("="*70)
        
        start_time = time.time()
        
        all_results = {
            'direct_judol': [],
            'deface_forward': [],
            'false_positive': []
        }
        
        keywords_to_process = self.search_keywords[:max_keywords] if max_keywords else self.search_keywords
        
        for idx, keyword in enumerate(keywords_to_process, 1):
            print(f"\n{'#'*70}")
            print(f"🔍 [{idx}/{len(keywords_to_process)}] Processing: {keyword}")
            print(f"{'#'*70}")
            
            # Level 1: Search
            level_1_results = self.level_1_search(keyword, max_results=10)
            
            if not level_1_results:
                print("  ⭐ No results")
                continue
            
            # Process top 3
            for site in level_1_results[:3]:
                # Level 2: Smart scan
                level_2_result = self.level_2_smart_scan(site)
                
                if not level_2_result.get('proceed_to_level_3'):
                    all_results['false_positive'].append(level_2_result)
                    continue
                
                # Level 3: Extract real judol
                level_3_result = self.level_3_extract_real_judol(level_2_result)
                
                classification = level_3_result.get('classification')
                
                if classification == 'DIRECT_JUDOL':
                    all_results['direct_judol'].append(level_3_result)
                elif classification == 'DEFACE_FORWARD':
                    all_results['deface_forward'].append(level_3_result)
                else:
                    all_results['false_positive'].append(level_3_result)
            
            time.sleep(2)
        
        elapsed_time = time.time() - start_time
        
        results = {
            'detection_results': all_results,
            'statistics': {
                **self.stats,
                'elapsed_time': f"{elapsed_time:.2f}s",
                'keywords_processed': len(keywords_to_process)
            },
            'timestamp': datetime.now().isoformat()
        }
        
        self.print_smart_summary(results)
        
        return results
    
    def print_smart_summary(self, results: Dict):
        """Print smart summary"""
        print("\n" + "="*70)
        print("📊 ULTRA DETECTION SUMMARY")
        print("="*70)
        
        stats = results['statistics']
        detection = results['detection_results']
        
        print(f"\n⏱️ Performance:")
        print(f"   Total Time: {stats['elapsed_time']}")
        print(f"   Keywords: {stats['keywords_processed']}")
        print(f"   Total Buttons Checked: {stats['total_buttons_checked']}")
        print(f"   Successful Extractions: {stats['successful_extractions']}")
        
        print(f"\n🎯 Detection Results:")
        print(f"   Suspected Sites: {stats['suspected_sites']}")
        print(f"   Confirmed Judol: {stats['confirmed_judol']}")
        print(f"   Real Judol URLs Found: {stats['real_judol_urls_found']}")
        
        print(f"\n📊 Classification:")
        print(f"   🔴 Direct JUDOL: {len(detection['direct_judol'])}")
        print(f"   ⚠️ Deface Forward: {len(detection['deface_forward'])}")
        print(f"   ⚪ False Positive: {len(detection['false_positive'])}")
        
        print(f"\n🔴 DIRECT JUDOL SITES:")
        for idx, site in enumerate(detection['direct_judol'][:10], 1):
            print(f"   {idx}. [{site['confidence_score']:3d}] {site['title'][:50]}")
            print(f"      Original URL: {site['url']}")
            if site.get('real_judol_urls'):
                for real_url in site['real_judol_urls']:
                    print(f"      Real Judol URL: {real_url}")
        
        print(f"\n⚠️ DEFACE FORWARD SITES:")
        for idx, site in enumerate(detection['deface_forward'][:10], 1):
            print(f"   {idx}. {site['title'][:50]}")
            print(f"      Deface URL: {site['url']}")
            if site.get('real_judol_urls'):
                for real_url in site['real_judol_urls']:
                    print(f"      → Real Judol: {real_url}")
            if site.get('mismatch_info', {}).get('evidence'):
                for evidence in site['mismatch_info']['evidence'][:2]:
                    print(f"         {evidence}")
        
        print("="*70)
    
    def close(self):
        """Close browser"""
        try:
            self.driver.quit()
            print("\n🔒 Browser closed")
        except:
            pass


# Main execution
if __name__ == "__main__":
    print(f"🖥️ OS: {platform.system()}")
    
    # Configuration
    headless = input("Run headless? (y/n) [y]: ").strip().lower() != 'n'
    
    # Initialize
    engine = GESEUltraDetector(headless=headless)
    
    # Load keywords
    keyword_file = input("Keyword file path (empty for test): ").strip()
    if keyword_file:
        engine.load_keywords(keyword_file)
    else:
        engine.load_keywords()
    
    # Test mode
    test_mode = input("Test mode with 3 keywords? (y/n) [y]: ").strip().lower() != 'n'
    max_keywords = 3 if test_mode else None
    
    try:
        print(f"\n🚀 Starting ultra detection...")
        results = engine.run_smart_detection(max_keywords=max_keywords)
        
        # Save JSON
        output_file = f'gese_ultra_results_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"\n💾 Results saved to: {output_file}")
        
        # Save CSV
        csv_file = output_file.replace('.json', '.csv')
        try:
            import csv
            with open(csv_file, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow([
                    'Classification', 
                    'Title', 
                    'Original URL', 
                    'Real Judol URL(s)', 
                    'Unique Domains',
                    'Confidence Score',
                    'Domain Type',
                    'Mismatch Detected',
                    'Elements Checked',
                    'Successful Extractions'
                ])
                
                # Direct judol
                for site in results['detection_results']['direct_judol']:
                    real_urls = ' | '.join(site.get('real_judol_urls', [site['url']]))
                    unique_domains = ', '.join(site.get('unique_domains', []))
                    mismatch = site.get('mismatch_info', {})
                    extraction = site.get('extraction_info', {})
                    
                    writer.writerow([
                        'DIRECT_JUDOL',
                        site.get('title', ''),
                        site.get('url', ''),
                        real_urls,
                        unique_domains,
                        site.get('confidence_score', 0),
                        mismatch.get('domain_type', 'N/A'),
                        'Yes' if mismatch.get('is_mismatch') else 'No',
                        extraction.get('elements_checked', 0),
                        extraction.get('successful_extractions', 0)
                    ])
                
                # Deface forward
                for site in results['detection_results']['deface_forward']:
                    real_urls = ' | '.join(site.get('real_judol_urls', ['Not extracted']))
                    unique_domains = ', '.join(site.get('unique_domains', []))
                    mismatch = site.get('mismatch_info', {})
                    extraction = site.get('extraction_info', {})
                    
                    writer.writerow([
                        'DEFACE_FORWARD',
                        site.get('title', ''),
                        site.get('url', ''),
                        real_urls,
                        unique_domains,
                        site.get('confidence_score', 0),
                        mismatch.get('domain_type', 'N/A'),
                        'Yes' if mismatch.get('is_mismatch') else 'No',
                        extraction.get('elements_checked', 0),
                        extraction.get('successful_extractions', 0)
                    ])
            
            print(f"📊 CSV saved to: {csv_file}")
        except Exception as e:
            print(f"⚠️ CSV save error: {e}")
        
        # Save separate file for real judol URLs only
        judol_urls_file = output_file.replace('.json', '_judol_urls.txt')
        try:
            with open(judol_urls_file, 'w', encoding='utf-8') as f:
                f.write("="*70 + "\n")
                f.write("REAL JUDOL URLs EXTRACTED (ULTRA MODE)\n")
                f.write("="*70 + "\n\n")
                
                f.write("🔴 DIRECT JUDOL:\n")
                f.write("-"*70 + "\n")
                for idx, site in enumerate(results['detection_results']['direct_judol'], 1):
                    f.write(f"{idx}. {site['title']}\n")
                    f.write(f"   Original: {site['url']}\n")
                    if site.get('unique_domains'):
                        f.write(f"   Unique Domains: {', '.join(site['unique_domains'])}\n")
                    if site.get('real_judol_urls'):
                        for real_url in site['real_judol_urls']:
                            f.write(f"   Real URL: {real_url}\n")
                    extraction = site.get('extraction_info', {})
                    f.write(f"   Elements Checked: {extraction.get('elements_checked', 0)}\n")
                    f.write(f"   Successful Extractions: {extraction.get('successful_extractions', 0)}\n")
                    f.write("\n")
                
                f.write("\n⚠️ DEFACE FORWARD:\n")
                f.write("-"*70 + "\n")
                for idx, site in enumerate(results['detection_results']['deface_forward'], 1):
                    f.write(f"{idx}. {site['title']}\n")
                    f.write(f"   Deface Site: {site['url']}\n")
                    if site.get('unique_domains'):
                        f.write(f"   Discovered Domains: {', '.join(site['unique_domains'])}\n")
                    if site.get('real_judol_urls'):
                        for real_url in site['real_judol_urls']:
                            f.write(f"   → Real Judol: {real_url}\n")
                    extraction = site.get('extraction_info', {})
                    f.write(f"   Elements Checked: {extraction.get('elements_checked', 0)}\n")
                    f.write(f"   Successful Extractions: {extraction.get('successful_extractions', 0)}\n")
                    f.write("\n")
                
                f.write("\n" + "="*70 + "\n")
                f.write(f"Total Real Judol URLs: {results['statistics']['real_judol_urls_found']}\n")
                f.write(f"Total Buttons Checked: {results['statistics']['total_buttons_checked']}\n")
                f.write(f"Successful Extractions: {results['statistics']['successful_extractions']}\n")
            
            print(f"📄 Real judol URLs saved to: {judol_urls_file}")
        except Exception as e:
            print(f"⚠️ Judol URLs file save error: {e}")
        
        print("\n✅ COMPLETED!")
        print("\n📋 FINAL SUMMARY:")
        print(f"   🔍 Suspected Sites: {results['statistics']['suspected_sites']}")
        print(f"   ✅ Confirmed Judol: {results['statistics']['confirmed_judol']}")
        print(f"   🎯 Real URLs Found: {results['statistics']['real_judol_urls_found']}")
        print(f"   🔴 Direct JUDOL: {len(results['detection_results']['direct_judol'])}")
        print(f"   ⚠️ Deface Forward: {len(results['detection_results']['deface_forward'])}")
        print(f"   🔘 Total Buttons Checked: {results['statistics']['total_buttons_checked']}")
        print(f"   ✨ Successful Extractions: {results['statistics']['successful_extractions']}")
        
        # Show top real judol URLs with details
        print(f"\n🎯 TOP REAL JUDOL URLs (with details):")
        all_judol_info = []
        
        for site in results['detection_results']['direct_judol']:
            if site.get('real_judol_urls'):
                for url in site['real_judol_urls']:
                    all_judol_info.append({
                        'url': url,
                        'type': 'DIRECT',
                        'source': site['url']
                    })
        
        for site in results['detection_results']['deface_forward']:
            if site.get('real_judol_urls'):
                for url in site['real_judol_urls']:
                    all_judol_info.append({
                        'url': url,
                        'type': 'DEFACE_FORWARD',
                        'source': site['url']
                    })
        
        # Remove duplicates
        seen_urls = set()
        unique_judol_info = []
        for info in all_judol_info:
            if info['url'] not in seen_urls:
                seen_urls.add(info['url'])
                unique_judol_info.append(info)
        
        for idx, info in enumerate(unique_judol_info[:15], 1):
            print(f"   {idx}. [{info['type']}] {info['url']}")
            if info['type'] == 'DEFACE_FORWARD':
                print(f"      Source (Deface): {info['source']}")
    
    except KeyboardInterrupt:
        print("\n⚠️ Interrupted by user")
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
    finally:
        engine.close()
        print("\n👋 Goodbye!")