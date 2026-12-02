# 🎯 GAMBLING SLAYER - QUICK REFERENCE CARD

**Project:** Autonomous Threat Intelligence Platform  
**Deadline:** 30 November 2024 (11 days left!)  
**Status:** Backend MVP Complete ✅

---

## ⚡ QUICK START (5 Minutes)

```bash
# 1. Setup (one command)
cd backend
python setup_backend.py

# 2. Start server
python main.py

# 3. Test
python test_api.py

# 4. Open browser
http://localhost:8000/docs
```

**Done! API is running.** 🎉

---

## 📂 WHERE ARE THE FILES?

All files created today are in: `/mnt/user-data/outputs/`

**Copy these to your project:**
```
outputs/main.py                    → backend/main.py
outputs/routes.py                  → backend/app/api/routes.py
outputs/test_api.py                → backend/test_api.py
outputs/test_gese_diagnostic.py    → backend/test_gese_diagnostic.py
outputs/test_scraping_improved.py  → backend/test_scraping_improved.py
outputs/setup_backend.py           → backend/setup_backend.py
outputs/BACKEND_GUIDE.md           → backend/docs/BACKEND_GUIDE.md
outputs/FIX_GUIDE.md               → backend/docs/FIX_GUIDE.md
outputs/CHECKPOINT_UPDATE.md       → backend/docs/CHECKPOINT_UPDATE.md
```

**Or let setup script do it automatically!**

---

## 🔧 ESSENTIAL COMMANDS

### Start Server
```bash
python main.py                          # Standard
uvicorn main:app --reload              # With auto-reload
run_server.bat                         # Windows shortcut
./run_server.sh                        # Linux/Mac shortcut
```

### Test API
```bash
python test_api.py                     # Full test suite
python test_api.py --interactive       # Menu mode
curl http://localhost:8000/api/stats   # Single endpoint
```

### Test GESE
```bash
python test_gese_diagnostic.py         # System check
python test_scraping_improved.py       # Scraping test
python gese_engine.py                  # Full detection
```

### Database (When Ready)
```bash
alembic init alembic                   # Initialize
alembic revision --autogenerate        # Create migration
alembic upgrade head                   # Apply migration
```

---

## 🌐 API ENDPOINTS

**Base URL:** `http://localhost:8000`

### Core
- `GET /` - Root
- `GET /health` - Health check
- `GET /api/info` - API info
- `GET /api/stats` - Statistics

### GESE Detection
- `POST /api/gese/scan` - Trigger scan
- `GET /api/gese/scan/{id}` - Scan status
- `GET /api/gese/detections` - List detections
- `GET /api/gese/detections/{id}` - Detection details
- `GET /api/gese/export` - Export results

### NERE Reporting
- `POST /api/nere/report` - Submit report
- `GET /api/nere/report/{id}` - Report status
- `GET /api/nere/stats` - NERE stats

### Dashboard
- `GET /api/dashboard/summary` - Dashboard data
- `GET /api/dashboard/trends` - Trend charts

**Full docs:** http://localhost:8000/docs

---

## 🐛 TROUBLESHOOTING

### "Port 8000 already in use"
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <number> /F

# Linux/Mac
lsof -i :8000
kill -9 <PID>
```

### "Module not found"
```bash
pip install -r requirements.txt
```

### "GESE returns empty results"
```bash
# Check diagnostic
python test_gese_diagnostic.py

# Test scraping
python test_scraping_improved.py

# Follow fix guide
# See: FIX_GUIDE.md
```

### "Google blocking requests"
- Wait 5-10 minutes
- Use VPN
- Check `FIX_GUIDE.md` for solutions

---

## 📊 PROJECT STATUS

### ✅ Complete (Today)
- [x] GESE Engine V4 (with fixes)
- [x] FastAPI backend structure
- [x] 15 API endpoints
- [x] Mock data for testing
- [x] Comprehensive testing tools
- [x] Complete documentation

### ⏳ Next Phase
- [ ] Fix GESE if Google blocks
- [ ] Database integration
- [ ] Frontend development
- [ ] Real-time scanning
- [ ] Deployment

---

## 🎯 RECOMMENDED WORKFLOW

### For Demo/Lomba (Fastest):
```
1. Start API server ✓
2. Test with mock data ✓
3. Build frontend (2-3 days)
4. Connect to API (1 day)
5. Polish & demo prep (2 days)
```

### For Production (Complete):
```
1. Fix GESE engine (1 day)
2. Database setup (1 day)
3. Connect real GESE (1 day)
4. Frontend (3 days)
5. Testing & polish (2 days)
```

**Time to deadline:** 11 days  
**Recommended:** Demo approach first!

---

## 📁 KEY FILES

| File | Purpose | Lines |
|------|---------|-------|
| `main.py` | FastAPI app | 242 |
| `routes.py` | API endpoints | 502 |
| `gese_engine.py` | Detection engine | 1088 |
| `test_api.py` | API tests | 198 |
| `.env` | Configuration | - |
| `BACKEND_GUIDE.md` | Documentation | 520 |

**Total:** ~2,550 lines of code & docs created today!

---

## 💡 TIPS & TRICKS

### Testing Single Endpoint
```python
import requests
response = requests.get('http://localhost:8000/api/stats')
print(response.json())
```

### Quick API Status Check
```bash
curl http://localhost:8000/health
```

### View Logs
```bash
# Run server with debug logs
uvicorn main:app --log-level debug
```

### Change Port
```bash
# Edit .env
PORT=8080

# Or command line
python main.py --port 8080
```

---

## 🚀 NEXT SESSION PREP

**Before next session:**
1. ✅ Download all files from outputs
2. ✅ Run setup_backend.py
3. ✅ Test API with test_api.py
4. ✅ Read BACKEND_GUIDE.md
5. ✅ Decide: Frontend or Database first?

**Bring to next session:**
- This QUICK_REFERENCE.md
- CHECKPOINT_UPDATE.md
- Any errors you encountered
- Your choice: Frontend vs Database

---

## 📞 EMERGENCY COMMANDS

### Everything Broken?
```bash
# Nuclear option: fresh start
cd backend
rm -rf venv
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
python main.py
```

### Quick Test
```bash
# Minimal test
python -c "import fastapi; print('FastAPI OK')"
python -c "import selenium; print('Selenium OK')"
```

### Server Won't Stop?
```bash
# Windows
taskkill /F /IM python.exe

# Linux/Mac  
pkill -9 python
```

---

## 🎉 SUCCESS INDICATORS

**API is working if:**
- ✅ Server starts without errors
- ✅ http://localhost:8000 returns JSON
- ✅ http://localhost:8000/docs loads Swagger UI
- ✅ test_api.py completes without errors

**GESE is working if:**
- ✅ test_gese_diagnostic.py passes all checks
- ✅ test_scraping_improved.py finds results
- ✅ gese_engine.py returns detections

**Ready for frontend if:**
- ✅ API working
- ✅ All endpoints return data
- ✅ CORS configured
- ✅ Mock data present

---

## 📚 DOCUMENTATION LINKS

- **Complete Backend Guide:** `BACKEND_GUIDE.md`
- **GESE Troubleshooting:** `FIX_GUIDE.md`
- **Progress Checkpoint:** `CHECKPOINT_UPDATE.md`
- **Original Checkpoint:** (from previous session)
- **API Docs (Live):** http://localhost:8000/docs

---

## ⏰ TIMELINE SNAPSHOT

| Day | Date | Task | Status |
|-----|------|------|--------|
| 1-2 | Nov 19-20 | Backend API | ✅ Done |
| 3-5 | Nov 21-23 | Frontend | ⏳ Next |
| 6-7 | Nov 24-25 | Integration | ⏳ Pending |
| 8-9 | Nov 26-27 | Polish | ⏳ Pending |
| 10-11 | Nov 28-29 | Demo Prep | ⏳ Pending |
| 12 | Nov 30 | Submit! | 🎯 Goal |

---

## 🔥 MOTIVATION

**Progress Today:**
- ✅ 1,800+ lines of code
- ✅ 900+ lines of documentation  
- ✅ 11 files created
- ✅ Complete backend MVP
- ✅ Testing infrastructure

**What's Left:**
- Frontend (40%)
- Database (20%)
- Integration & Polish (20%)
- Demo Prep (20%)

**Can we finish?** ABSOLUTELY! 💪

**11 days = plenty of time!**

---

## 🎯 FINAL CHECKLIST

**Today's Session:**
- [x] GESE diagnostic tools
- [x] Multi-strategy scraping
- [x] Complete FastAPI backend
- [x] All API endpoints
- [x] Testing scripts
- [x] Documentation
- [x] Setup automation

**Next Session:**
- [ ] Choose path (Frontend/Database)
- [ ] Setup environment
- [ ] Start implementation
- [ ] Test integration

**For Lomba:**
- [ ] Working demo
- [ ] Video recording
- [ ] Presentation
- [ ] Documentation
- [ ] Submission

---

**You're crushing it! Keep going! 🚀**

**Last Updated:** 2024-11-19  
**Files:** Ready to use  
**Status:** Backend MVP ✅  
**Confidence:** 💯
