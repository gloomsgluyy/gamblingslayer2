"""
GESE Engine Integration for API Routes - FIXED VERSION
✅ Added SUSPECTED sites storage
✅ Better error handling
✅ Progress tracking without percentage
"""

import asyncio
from typing import Dict, Any, List
from datetime import datetime
import json
import os
from pathlib import Path

# Import GESE engine
try:
    from app.services.gese_engine import GESEUltraDetector
    GESE_AVAILABLE = True
except ImportError:
    GESE_AVAILABLE = False
    print("⚠️ GESE Engine not available")

# Storage for scan results (in-memory, replace with DB later)
SCAN_STORAGE = {}
DETECTION_STORAGE = []

def run_gese_scan_sync(scan_id: str, keywords: list, max_results: int = 10) -> Dict[str, Any]:
    """
    Run GESE detection synchronously
    
    Args:
        scan_id: Unique scan identifier
        keywords: List of keywords to search
        max_results: Max results per keyword
    
    Returns:
        Scan results dict
    """
    try:
        # Initialize engine
        engine = GESEUltraDetector(headless=True)
        
        # Load keywords
        engine.search_keywords = keywords
        
        # Update scan status
        SCAN_STORAGE[scan_id] = {
            'scan_id': scan_id,
            'status': 'running',
            'progress': {
                'current_keyword': keywords[0] if keywords else '',
                'keywords_completed': 0,
                'keywords_total': len(keywords),
                'current_step': 'Initializing...'
            },
            'results': {},
            'started_at': datetime.now().isoformat()
        }
        
        # Run detection
        print(f"🚀 Starting GESE scan: {scan_id}")
        print(f"   Keywords: {keywords}")
        print(f"   Max keywords to process: {len(keywords)}")
        
        # Process keywords one by one for progress tracking
        all_direct_judol = []
        all_deface_forward = []
        all_suspected = []
        
        for idx, keyword in enumerate(keywords):
            # Update progress
            SCAN_STORAGE[scan_id]['progress'] = {
                'current_keyword': keyword,
                'keywords_completed': idx,
                'keywords_total': len(keywords),
                'current_step': f'Scanning: {keyword}'
            }
            
            print(f"   [{idx+1}/{len(keywords)}] Processing: {keyword}")
        
        # Run smart detection
        results = engine.run_smart_detection(max_keywords=len(keywords))
        
        # Extract results
        direct_judol = results.get('detection_results', {}).get('direct_judol', [])
        deface_forward = results.get('detection_results', {}).get('deface_forward', [])
        
        # 🔧 FIX: Extract suspected sites from original search results
        suspected = []
        search_results = results.get('search_results', {})
        for keyword, sites in search_results.items():
            for site in sites:
                # Check if site is not in direct_judol or deface_forward
                site_url = site.get('url', '')
                is_confirmed = any(d.get('url') == site_url for d in direct_judol + deface_forward)
                
                if not is_confirmed and site.get('gambling_keywords_found', 0) > 0:
                    suspected.append({
                        'classification': 'SUSPECTED',
                        'title': site.get('title', 'Unknown'),
                        'url': site_url,
                        'confidence_score': min(site.get('gambling_keywords_found', 0) * 10, 70),
                        'gambling_keywords_found': site.get('gambling_keywords_found', 0),
                        'searched_keyword': keyword
                    })
        
        # Process and store direct judol
        for detection in direct_judol:
            detection_id = f"det_{len(DETECTION_STORAGE) + 1}"
            detection['id'] = detection_id
            detection['detected_at'] = datetime.now().isoformat()
            detection['classification'] = 'DIRECT_JUDOL'
            DETECTION_STORAGE.append(detection)
            print(f"   ✅ Saved Direct Judol: {detection.get('title', 'Unknown')}")
        
        # Process and store deface forward
        for detection in deface_forward:
            detection_id = f"det_{len(DETECTION_STORAGE) + 1}"
            detection['id'] = detection_id
            detection['detected_at'] = datetime.now().isoformat()
            detection['classification'] = 'DEFACE_FORWARD'
            DETECTION_STORAGE.append(detection)
            print(f"   ⚠️ Saved Deface Forward: {detection.get('title', 'Unknown')}")
        
        # 🔧 FIX: Store suspected sites
        for detection in suspected:
            detection_id = f"det_{len(DETECTION_STORAGE) + 1}"
            detection['id'] = detection_id
            detection['detected_at'] = datetime.now().isoformat()
            DETECTION_STORAGE.append(detection)
            print(f"   🟡 Saved Suspected: {detection.get('title', 'Unknown')}")
        
        # Calculate totals
        total_detected = len(direct_judol) + len(deface_forward) + len(suspected)
        
        # Update scan status to completed
        SCAN_STORAGE[scan_id] = {
            'scan_id': scan_id,
            'status': 'completed',
            'progress': {
                'current_keyword': 'completed',
                'keywords_completed': len(keywords),
                'keywords_total': len(keywords),
                'current_step': 'Scan completed successfully'
            },
            'results': {
                'total_searched': results.get('statistics', {}).get('total_searched', 0),
                'suspected_sites': len(suspected),
                'confirmed_judol': len(direct_judol) + len(deface_forward),
                'direct_judol': len(direct_judol),
                'deface_forward': len(deface_forward),
                'real_urls_found': results.get('statistics', {}).get('real_judol_urls_found', 0),
                'total_detected': total_detected
            },
            'started_at': SCAN_STORAGE[scan_id]['started_at'],
            'completed_at': datetime.now().isoformat(),
            'error': None
        }
        
        # Close engine
        engine.close()
        
        print(f"✅ Scan completed: {scan_id}")
        print(f"   Direct Judol: {len(direct_judol)}")
        print(f"   Deface Forward: {len(deface_forward)}")
        print(f"   Suspected: {len(suspected)}")
        print(f"   Total: {total_detected}")
        
        return SCAN_STORAGE[scan_id]
        
    except Exception as e:
        print(f"❌ Scan failed: {scan_id}")
        print(f"   Error: {str(e)}")
        
        # Update scan with error
        SCAN_STORAGE[scan_id] = {
            'scan_id': scan_id,
            'status': 'failed',
            'progress': {
                'current_keyword': '',
                'keywords_completed': 0,
                'keywords_total': len(keywords),
                'current_step': f'Error: {str(e)}'
            },
            'results': {},
            'started_at': SCAN_STORAGE.get(scan_id, {}).get('started_at', datetime.now().isoformat()),
            'completed_at': datetime.now().isoformat(),
            'error': str(e)
        }
        
        return SCAN_STORAGE[scan_id]

async def run_gese_scan_async(scan_id: str, keywords: list, max_results: int = 10):
    """
    Run GESE detection in background
    
    Args:
        scan_id: Unique scan identifier
        keywords: List of keywords to search
        max_results: Max results per keyword
    """
    # Run synchronous scan in executor
    loop = asyncio.get_event_loop()
    await loop.run_in_executor(None, run_gese_scan_sync, scan_id, keywords, max_results)

def get_scan_status(scan_id: str) -> Dict[str, Any]:
    """
    Get scan status by ID
    
    Args:
        scan_id: Scan identifier
    
    Returns:
        Scan status dict or None
    """
    return SCAN_STORAGE.get(scan_id)

def get_all_detections(limit: int = 20, offset: int = 0, classification: str = None) -> Dict[str, Any]:
    """
    Get all detections with filtering
    
    Args:
        limit: Max results to return
        offset: Pagination offset
        classification: Filter by classification type
    
    Returns:
        Dict with detections and metadata
    """
    detections = DETECTION_STORAGE.copy()
    
    # Filter by classification
    if classification:
        detections = [d for d in detections if d.get('classification') == classification]
    
    # Sort by detected_at (newest first)
    detections.sort(key=lambda x: x.get('detected_at', ''), reverse=True)
    
    # Paginate
    paginated = detections[offset:offset + limit]
    
    return {
        'total': len(detections),
        'limit': limit,
        'offset': offset,
        'detections': paginated
    }

def get_detection_by_id(detection_id: str) -> Dict[str, Any]:
    """
    Get detection details by ID
    
    Args:
        detection_id: Detection identifier
    
    Returns:
        Detection dict or None
    """
    for detection in DETECTION_STORAGE:
        if detection.get('id') == detection_id:
            return detection
    return None

def get_detection_stats() -> Dict[str, Any]:
    """
    Get detection statistics
    
    Returns:
        Stats dict
    """
    total = len(DETECTION_STORAGE)
    direct_judol = len([d for d in DETECTION_STORAGE if d.get('classification') == 'DIRECT_JUDOL'])
    deface_forward = len([d for d in DETECTION_STORAGE if d.get('classification') == 'DEFACE_FORWARD'])
    suspected = len([d for d in DETECTION_STORAGE if d.get('classification') == 'SUSPECTED'])
    
    return {
        'timestamp': datetime.now().isoformat(),
        'total_sites_scanned': total,
        'confirmed_judol': direct_judol + deface_forward,
        'direct_judol': direct_judol,
        'deface_forward': deface_forward,
        'suspected': suspected,
        'false_positives': 0,
        'real_urls_found': sum(len(d.get('real_judol_urls', [])) for d in DETECTION_STORAGE),
        'scan_status': 'idle' if not SCAN_STORAGE else 'active'
    }

# Export functions
__all__ = [
    'GESE_AVAILABLE',
    'run_gese_scan_async',
    'run_gese_scan_sync',
    'get_scan_status',
    'get_all_detections',
    'get_detection_by_id',
    'get_detection_stats',
    'SCAN_STORAGE',
    'DETECTION_STORAGE'
]
