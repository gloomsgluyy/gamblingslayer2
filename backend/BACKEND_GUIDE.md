# 🚀 GAMBLING SLAYER - BACKEND API GUIDE

## 📋 Quick Start

### Prerequisites
- Python 3.9+ installed
- Chrome browser installed
- Virtual environment activated

### Installation & Running

```bash
# 1. Navigate to backend directory
cd backend

# 2. Activate virtual environment
# Windows PowerShell:
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process -Force
venv\Scripts\activate

# Windows CMD:
venv\Scripts\activate.bat

# Linux/Mac:
source venv/bin/activate

# 3. Install dependencies (if not done)
pip install -r requirements.txt

# 4. Run the API server
python main.py
```

**Server will start at:** `http://localhost:8000`

**API Documentation:** `http://localhost:8000/docs`

---

## 📁 File Structure

```
backend/
├── main.py                     # ✅ FastAPI app entry point
├── app/
│   ├── api/
│   │   └── routes.py          # ✅ API endpoints
│   ├── core/
│   │   ├── config.py          # ✅ Configuration
│   │   └── database.py        # ⏳ Database setup (pending)
│   ├── models/
│   │   └── site.py            # ⏳ Database models (pending)
│   ├── schemas/
│   │   └── site.py            # ⏳ Pydantic schemas (pending)
│   └── services/
│       └── gese_engine.py     # ✅ Detection engine
├── test_api.py                # ✅ API testing script
└── requirements.txt           # ✅ Dependencies
```

---

## 🔌 API Endpoints

### Core Endpoints

#### 1. Root & Health
```bash
# Root
GET /

# Health check
GET /health

# API info
GET /api/info
```

#### 2. Statistics
```bash
# Overall stats
GET /api/stats

# Dashboard summary
GET /api/dashboard/summary

# Detection trends
GET /api/dashboard/trends?period=7d
```

### GESE Detection Endpoints

#### 3. Trigger Scan
```bash
POST /api/gese/scan
Content-Type: application/json

{
  "keywords": ["gacor77", "slot88"],
  "max_results": 10,
  "headless": true
}
```

#### 4. Check Scan Status
```bash
GET /api/gese/scan/{scan_id}
```

#### 5. Get Detections
```bash
# All detections
GET /api/gese/detections?limit=20&offset=0

# Filter by classification
GET /api/gese/detections?classification=DIRECT_JUDOL

# Sort options
GET /api/gese/detections?sort_by=confidence_score&order=desc
```

#### 6. Detection Details
```bash
GET /api/gese/detections/{detection_id}
```

#### 7. Export Results
```bash
# JSON export
GET /api/gese/export?format=json

# CSV export
GET /api/gese/export?format=csv&classification=DIRECT_JUDOL
```

### NERE Reporting Endpoints

#### 8. Submit Report
```bash
POST /api/nere/report
Content-Type: application/json

{
  "url": "https://suspected-judol.com",
  "description": "Menawarkan slot online dengan bonus besar",
  "reporter_name": "Anonymous",
  "reporter_email": "optional@email.com",
  "evidence_type": "url"
}
```

#### 9. Check Report Status
```bash
GET /api/nere/report/{report_id}
```

#### 10. NERE Statistics
```bash
GET /api/nere/stats
```

---

## 🧪 Testing

### Run All Tests
```bash
python test_api.py
```

### Interactive Testing
```bash
python test_api.py --interactive
```

### Manual Testing with curl

**Test Root:**
```bash
curl http://localhost:8000/
```

**Test Stats:**
```bash
curl http://localhost:8000/api/stats
```

**Trigger Scan:**
```bash
curl -X POST http://localhost:8000/api/gese/scan \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["gacor77"], "max_results": 5}'
```

**Submit Report:**
```bash
curl -X POST http://localhost:8000/api/nere/report \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://test-judol.com",
    "description": "Test report"
  }'
```

---

## 📖 API Documentation

### Auto-Generated Docs

**Swagger UI:** `http://localhost:8000/docs`
- Interactive API documentation
- Try endpoints directly in browser
- See request/response schemas

**ReDoc:** `http://localhost:8000/redoc`
- Alternative documentation format
- Better for reading/printing

### Response Formats

All endpoints return JSON:

```json
{
  "status": "success",
  "data": {...},
  "timestamp": "2024-11-19T10:00:00"
}
```

Error responses:
```json
{
  "error": "Error Type",
  "message": "Detailed error message",
  "detail": {...}
}
```

---

## 🔧 Configuration

### Environment Variables (.env)

```env
# App Settings
APP_NAME=Gambling Slayer GESE
DEBUG=True
HOST=0.0.0.0
PORT=8000

# Keywords
SEARCH_KEYWORDS=gacor77,wd88,slot88,maxwin
CRITICAL_KEYWORDS=deposit,withdraw,saldo
PAYMENT_KEYWORDS=dana,gopay,ovo
GAMING_KEYWORDS=slot,casino,jackpot

# Scanning
SCRAPE_INTERVAL_MINUTES=30
MAX_RESULTS_PER_KEYWORD=10

# Database (when ready)
DATABASE_URL=postgresql://user:pass@localhost/gambling_slayer

# Redis (when ready)
REDIS_URL=redis://localhost:6379
```

### Updating Configuration

1. Edit `.env` file
2. Restart server
3. No code changes needed!

---

## 🎯 Integration with GESE Engine

### Connecting API to Detection Engine

**Current Status:** Mock data (for testing frontend)

**To integrate real GESE engine:**

1. **Import engine in routes.py:**
```python
from app.services.gese_engine import GESEUltraDetector
```

2. **Update scan trigger:**
```python
@router.post("/gese/scan")
async def trigger_gese_scan(scan_request: ScanRequest):
    engine = GESEUltraDetector(headless=scan_request.headless)
    engine.load_keywords()
    
    # Run scan
    results = engine.run_smart_detection(
        max_keywords=len(scan_request.keywords)
    )
    
    # Save to database
    # ... save results ...
    
    engine.close()
    return results
```

3. **Background Tasks (Celery):**
```python
from celery import Celery

celery_app = Celery('gambling_slayer')

@celery_app.task
def run_gese_scan(keywords, max_results):
    engine = GESEUltraDetector()
    results = engine.run_smart_detection()
    # Save to DB
    return results
```

---

## 📊 Database Integration (Next Step)

### Models to Create

**Site Model:**
```python
class Site(Base):
    id = Column(Integer, primary_key=True)
    classification = Column(String)
    title = Column(String)
    url = Column(String, unique=True)
    real_judol_urls = Column(JSON)
    confidence_score = Column(Integer)
    detected_at = Column(DateTime)
    # ... other fields
```

**Scan Model:**
```python
class Scan(Base):
    id = Column(Integer, primary_key=True)
    scan_id = Column(String, unique=True)
    status = Column(String)
    started_at = Column(DateTime)
    completed_at = Column(DateTime)
    results = relationship("Site")
```

### Database Setup

```bash
# Install PostgreSQL
# Create database
createdb gambling_slayer

# Run migrations
alembic upgrade head
```

---

## 🚀 Deployment

### Development Mode
```bash
python main.py
# or
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Production Mode
```bash
# With Gunicorn
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000

# With Docker
docker build -t gambling-slayer-api .
docker run -p 8000:8000 gambling-slayer-api
```

---

## 🐛 Troubleshooting

### Server won't start

**Error:** `Address already in use`
```bash
# Find process using port 8000
netstat -ano | findstr :8000
# Kill process
taskkill /PID <process_id> /F
```

**Error:** `ModuleNotFoundError`
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

### API returns errors

**Check logs:**
```bash
# Run with verbose logging
uvicorn main:app --log-level debug
```

**Validate request:**
- Use Swagger UI at `/docs`
- Check request format matches schema

### CORS errors (frontend)

**Add frontend URL to CORS middleware in main.py:**
```python
allow_origins=[
    "http://localhost:3000",  # React
    "http://localhost:5173",  # Vite
    "https://your-domain.com"  # Production
]
```

---

## 📝 Next Development Steps

### Phase 1: Complete MVP ✅
- [x] API structure
- [x] Mock endpoints
- [x] Documentation
- [x] Testing scripts

### Phase 2: Database Integration ⏳
- [ ] PostgreSQL setup
- [ ] SQLAlchemy models
- [ ] Alembic migrations
- [ ] Connect endpoints to DB

### Phase 3: Real GESE Integration ⏳
- [ ] Import GESE engine
- [ ] Background task queue
- [ ] Real-time scanning
- [ ] Result storage

### Phase 4: Advanced Features ⏳
- [ ] WebSocket for real-time updates
- [ ] Export to PDF/Excel
- [ ] Email notifications
- [ ] User authentication

---

## 📞 Support & Resources

**Documentation:**
- FastAPI Docs: https://fastapi.tiangolo.com
- Pydantic: https://docs.pydantic.dev
- SQLAlchemy: https://docs.sqlalchemy.org

**Project Files:**
- `FIX_GUIDE.md` - GESE engine troubleshooting
- `test_api.py` - API testing examples
- `main.py` - Entry point code
- `routes.py` - All endpoints

---

## ✅ Checklist

**Before connecting frontend:**
- [ ] Server starts successfully
- [ ] `/docs` accessible
- [ ] Test script passes
- [ ] CORS configured
- [ ] Mock data returns correctly

**Before production:**
- [ ] Database connected
- [ ] GESE engine integrated
- [ ] Background workers running
- [ ] Error handling complete
- [ ] Security headers added
- [ ] Rate limiting implemented

---

**Last Updated:** 2024-11-19  
**Version:** 1.0.0  
**Status:** MVP Ready for Frontend Integration
