# 🔧 GESE Module Bug Fix Installer for Windows
# PowerShell Script

Write-Host "================================================" -ForegroundColor Cyan
Write-Host "🔧 GESE MODULE BUG FIX INSTALLER (WINDOWS)" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

# Check if we're in the right directory
if (-not (Test-Path "backend") -or -not (Test-Path "frontend")) {
    Write-Host "❌ Error: Run this script from project root directory" -ForegroundColor Red
    Write-Host "   Expected structure:" -ForegroundColor Yellow
    Write-Host "   ├── backend/" -ForegroundColor Yellow
    Write-Host "   ├── frontend/" -ForegroundColor Yellow
    Write-Host "   └── install_fixes.ps1 (this file)" -ForegroundColor Yellow
    exit 1
}

Write-Host "📍 Current directory: $PWD" -ForegroundColor Blue
Write-Host ""

# Step 1: Backup existing files
Write-Host "📦 Step 1: Creating backups..." -ForegroundColor Yellow

if (Test-Path "backend\app\services\gese_integration.py") {
    Copy-Item "backend\app\services\gese_integration.py" "backend\app\services\gese_integration.OLD.py"
    Write-Host "   ✅ Backed up: gese_integration.py → gese_integration.OLD.py" -ForegroundColor Green
} else {
    Write-Host "   ⚠️  Warning: gese_integration.py not found" -ForegroundColor Yellow
}

if (Test-Path "frontend\src\components\GESEModule.jsx") {
    Copy-Item "frontend\src\components\GESEModule.jsx" "frontend\src\components\GESEModule.OLD.jsx"
    Write-Host "   ✅ Backed up: GESEModule.jsx → GESEModule.OLD.jsx" -ForegroundColor Green
} else {
    Write-Host "   ⚠️  Warning: GESEModule.jsx not found" -ForegroundColor Yellow
}

Write-Host ""

# Step 2: Copy fixed files
Write-Host "📥 Step 2: Installing fixed files..." -ForegroundColor Yellow

if (Test-Path "gese_integration_FIXED.py") {
    Copy-Item "gese_integration_FIXED.py" "backend\app\services\gese_integration.py"
    Write-Host "   ✅ Installed: gese_integration_FIXED.py" -ForegroundColor Green
} else {
    Write-Host "   ❌ Error: gese_integration_FIXED.py not found" -ForegroundColor Red
    Write-Host "   Make sure to download all files from outputs folder!" -ForegroundColor Yellow
    exit 1
}

if (Test-Path "GESEModule_FIXED.jsx") {
    Copy-Item "GESEModule_FIXED.jsx" "frontend\src\components\GESEModule.jsx"
    Write-Host "   ✅ Installed: GESEModule_FIXED.jsx" -ForegroundColor Green
} else {
    Write-Host "   ❌ Error: GESEModule_FIXED.jsx not found" -ForegroundColor Red
    Write-Host "   Make sure to download all files from outputs folder!" -ForegroundColor Yellow
    exit 1
}

Write-Host ""

# Step 3: Verify installation
Write-Host "🔍 Step 3: Verifying installation..." -ForegroundColor Yellow

$backendContent = Get-Content "backend\app\services\gese_integration.py" -Raw
if ($backendContent -match "FIX:") {
    Write-Host "   ✅ Backend: Fixed version detected" -ForegroundColor Green
} else {
    Write-Host "   ⚠️  Backend: Fix markers not found" -ForegroundColor Yellow
}

$frontendContent = Get-Content "frontend\src\components\GESEModule.jsx" -Raw
if ($frontendContent -match "FIX:") {
    Write-Host "   ✅ Frontend: Fixed version detected" -ForegroundColor Green
} else {
    Write-Host "   ⚠️  Frontend: Fix markers not found" -ForegroundColor Yellow
}

Write-Host ""

# Step 4: Instructions for restarting services
Write-Host "🔄 Step 4: Restart services manually..." -ForegroundColor Yellow
Write-Host ""
Write-Host "   Please restart your services:" -ForegroundColor Cyan
Write-Host ""
Write-Host "   Backend (in one terminal):" -ForegroundColor White
Write-Host "   cd backend" -ForegroundColor Gray
Write-Host "   python main.py" -ForegroundColor Gray
Write-Host ""
Write-Host "   Frontend (in another terminal):" -ForegroundColor White
Write-Host "   cd frontend" -ForegroundColor Gray
Write-Host "   npm run dev" -ForegroundColor Gray
Write-Host ""

# Summary
Write-Host "================================================" -ForegroundColor Cyan
Write-Host "✅ INSTALLATION COMPLETE!" -ForegroundColor Green
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "📊 Service URLs:" -ForegroundColor Blue
Write-Host "   Backend:  http://localhost:8000" -ForegroundColor White
Write-Host "   Frontend: http://localhost:5173" -ForegroundColor White
Write-Host ""
Write-Host "🔧 Fixes Applied:" -ForegroundColor Blue
Write-Host "   ✅ Bug 1: Classification badge display" -ForegroundColor White
Write-Host "   ✅ Bug 2: Stats remain global" -ForegroundColor White
Write-Host "   ✅ Bug 3: Check Manually button added" -ForegroundColor White
Write-Host "   ✅ Bug 4: Progress bar without percentage" -ForegroundColor White
Write-Host "   ✅ Bug 5: Suspected sites storage" -ForegroundColor White
Write-Host ""
Write-Host "📋 Next Steps:" -ForegroundColor Yellow
Write-Host "   1. Restart backend and frontend (see above)" -ForegroundColor White
Write-Host "   2. Open http://localhost:5173 in browser" -ForegroundColor White
Write-Host "   3. Go to GESE Module" -ForegroundColor White
Write-Host "   4. Test all 5 bug fixes" -ForegroundColor White
Write-Host ""
Write-Host "================================================" -ForegroundColor Cyan
Write-Host "🎉 Happy Testing!" -ForegroundColor Green
Write-Host "================================================" -ForegroundColor Cyan
