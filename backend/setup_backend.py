#!/usr/bin/env python3
"""
GAMBLING SLAYER - AUTOMATED BACKEND SETUP
Sets up the entire backend API in one command
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path
from datetime import datetime

class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'
    BOLD = '\033[1m'

def print_header(text):
    print(f"\n{Colors.HEADER}{Colors.BOLD}{'='*70}")
    print(f"  {text}")
    print(f"{'='*70}{Colors.END}\n")

def print_step(step_num, text):
    print(f"{Colors.CYAN}{Colors.BOLD}[STEP {step_num}]{Colors.END} {text}")

def print_success(text):
    print(f"{Colors.GREEN}✅ {text}{Colors.END}")

def print_error(text):
    print(f"{Colors.RED}❌ {text}{Colors.END}")

def print_warning(text):
    print(f"{Colors.YELLOW}⚠️  {text}{Colors.END}")

def print_info(text):
    print(f"{Colors.BLUE}ℹ️  {text}{Colors.END}")

def check_python_version():
    """Check if Python version is 3.9+"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 9):
        print_error(f"Python 3.9+ required, found {version.major}.{version.minor}")
        return False
    print_success(f"Python {version.major}.{version.minor}.{version.micro}")
    return True

def check_chrome_installed():
    """Check if Chrome is installed"""
    try:
        if sys.platform == "win32":
            chrome_paths = [
                r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"
            ]
            for path in chrome_paths:
                if os.path.exists(path):
                    print_success("Chrome browser found")
                    return True
        else:
            result = subprocess.run(["which", "google-chrome"], capture_output=True)
            if result.returncode == 0:
                print_success("Chrome browser found")
                return True
        
        print_warning("Chrome not detected (might be installed in non-standard location)")
        return True
    except:
        print_warning("Could not verify Chrome installation")
        return True

def create_directory_structure():
    """Create all necessary directories"""
    directories = [
        "app",
        "app/api",
        "app/core",
        "app/models",
        "app/schemas",
        "app/services",
        "app/workers",
        "tests",
        "logs",
        "exports"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print_success(f"Created: {directory}/")
    
    # Create __init__.py files
    init_files = [
        "app/__init__.py",
        "app/api/__init__.py",
        "app/core/__init__.py",
        "app/models/__init__.py",
        "app/schemas/__init__.py",
        "app/services/__init__.py",
        "app/workers/__init__.py"
    ]
    
    for init_file in init_files:
        Path(init_file).touch()
    
    print_success("Created all __init__.py files")

def copy_uploaded_files():
    """Copy uploaded files to correct locations"""
    file_mappings = {
        "main.py": "main.py",
        "routes.py": "app/api/routes.py",
        "gese_engine.py": "app/services/gese_engine.py"
    }
    
    print_info("Looking for uploaded files to copy...")
    
    # Files should be in /mnt/user-data/outputs
    source_dir = "/mnt/user-data/outputs"
    
    for source_name, dest_path in file_mappings.items():
        source_file = f"{source_dir}/{source_name}"
        if os.path.exists(source_file):
            shutil.copy2(source_file, dest_path)
            print_success(f"Copied: {source_name} → {dest_path}")
        else:
            print_warning(f"File not found: {source_name} (will need manual copy)")

def create_requirements_txt():
    """Create requirements.txt with all dependencies"""
    requirements = """fastapi==0.104.1
uvicorn[standard]==0.24.0
requests==2.31.0
beautifulsoup4==4.12.2
python-dotenv==1.0.0
selenium==4.15.0
webdriver-manager==4.0.1
psutil==5.9.6
pydantic==2.5.0
python-multipart==0.0.6
# Database (uncomment when ready)
# sqlalchemy==2.0.23
# psycopg2-binary==2.9.9
# alembic==1.13.0
# Async tasks (uncomment when ready)
# celery==5.3.4
# redis==5.0.1
# Testing
pytest==7.4.3
httpx==0.25.2
"""
    
    with open("requirements.txt", "w") as f:
        f.write(requirements)
    
    print_success("Created requirements.txt")

def create_env_file():
    """Create .env configuration file"""
    env_content = """# Gambling Slayer GESE - Configuration
# Generated: {timestamp}

# ============================================================================
# APP SETTINGS
# ============================================================================
APP_NAME=Gambling Slayer GESE
DEBUG=True
HOST=0.0.0.0
PORT=8000

# ============================================================================
# DETECTION KEYWORDS
# ============================================================================
SEARCH_KEYWORDS=gacor77,wd88,goal77,slot88,maxwin,gates of olympus,slot gacor,deposit 10rb
CRITICAL_KEYWORDS=deposit,withdraw,saldo,daftar sekarang,login member,bonus new member
PAYMENT_KEYWORDS=dana,gopay,ovo,bank transfer,pulsa,qris,e-wallet
GAMING_KEYWORDS=slot,casino,poker,togel,bola,rtp,jackpot,maxwin,gacor,pragmatic play
DEFACE_KEYWORDS=hacked by,defaced by,pwned,owned by

# ============================================================================
# SCRAPING CONFIGURATION
# ============================================================================
SCRAPE_INTERVAL_MINUTES=30
MAX_RESULTS_PER_KEYWORD=10

# ============================================================================
# DATABASE (Uncomment when ready to use PostgreSQL)
# ============================================================================
# DATABASE_URL=postgresql://username:password@localhost:5432/gambling_slayer
# DATABASE_ECHO=False

# ============================================================================
# REDIS (Uncomment when ready for Celery)
# ============================================================================
# REDIS_URL=redis://localhost:6379/0

# ============================================================================
# CELERY (Uncomment when ready for background tasks)
# ============================================================================
# CELERY_BROKER_URL=redis://localhost:6379/0
# CELERY_RESULT_BACKEND=redis://localhost:6379/0

# ============================================================================
# SECURITY (For production)
# ============================================================================
# SECRET_KEY=your-secret-key-here-change-in-production
# CORS_ORIGINS=http://localhost:3000,http://localhost:5173
""".format(timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    
    with open(".env", "w") as f:
        f.write(env_content)
    
    print_success("Created .env configuration file")

def install_dependencies():
    """Install Python dependencies"""
    print_info("Installing dependencies (this may take a few minutes)...")
    
    try:
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
            check=True,
            capture_output=True
        )
        print_success("All dependencies installed")
        return True
    except subprocess.CalledProcessError as e:
        print_error("Failed to install dependencies")
        print(e.stderr.decode())
        return False

def create_test_scripts():
    """Create test scripts"""
    # Copy test scripts from outputs
    test_scripts = [
        "test_api.py",
        "test_gese_diagnostic.py",
        "test_scraping_improved.py"
    ]
    
    source_dir = "/mnt/user-data/outputs"
    
    for script in test_scripts:
        source = f"{source_dir}/{script}"
        if os.path.exists(source):
            shutil.copy2(source, script)
            print_success(f"Created: {script}")

def create_readme():
    """Copy comprehensive guides"""
    guides = [
        "BACKEND_GUIDE.md",
        "FIX_GUIDE.md"
    ]
    
    source_dir = "/mnt/user-data/outputs"
    
    for guide in guides:
        source = f"{source_dir}/{guide}"
        if os.path.exists(source):
            shutil.copy2(source, guide)
            print_success(f"Created: {guide}")

def create_run_scripts():
    """Create convenience run scripts"""
    
    # Windows batch file
    with open("run_server.bat", "w") as f:
        f.write("""@echo off
echo ======================================
echo Starting Gambling Slayer API Server
echo ======================================
echo.

REM Activate virtual environment
call venv\\Scripts\\activate

REM Run server
python main.py

pause
""")
    
    # Linux/Mac shell script
    with open("run_server.sh", "w") as f:
        f.write("""#!/bin/bash

echo "======================================"
echo "Starting Gambling Slayer API Server"
echo "======================================"
echo

# Activate virtual environment
source venv/bin/activate

# Run server
python main.py
""")
    
    # Make shell script executable (on Unix)
    try:
        os.chmod("run_server.sh", 0o755)
    except:
        pass
    
    print_success("Created run scripts: run_server.bat, run_server.sh")

def main():
    """Main setup function"""
    print_header("🚀 GAMBLING SLAYER - AUTOMATED BACKEND SETUP")
    
    print("This script will set up the complete backend API structure.\n")
    print("What will be created:")
    print("  • Directory structure")
    print("  • Configuration files (.env)")
    print("  • Requirements and dependencies")
    print("  • Test scripts")
    print("  • Documentation")
    print("  • Run scripts\n")
    
    response = input("Continue? (y/n): ").strip().lower()
    if response != 'y':
        print("\n👋 Setup cancelled.")
        return
    
    # Step 1: Check prerequisites
    print_header("STEP 1: Checking Prerequisites")
    
    print_step(1, "Checking Python version...")
    if not check_python_version():
        print_error("Setup aborted: Python version too old")
        return
    
    print_step(2, "Checking Chrome installation...")
    check_chrome_installed()
    
    # Step 2: Create structure
    print_header("STEP 2: Creating Directory Structure")
    create_directory_structure()
    
    # Step 3: Create configuration
    print_header("STEP 3: Creating Configuration Files")
    create_requirements_txt()
    create_env_file()
    
    # Step 4: Copy uploaded files
    print_header("STEP 4: Copying Application Files")
    copy_uploaded_files()
    
    # Step 5: Install dependencies
    print_header("STEP 5: Installing Dependencies")
    install_choice = input("Install Python packages now? (y/n): ").strip().lower()
    if install_choice == 'y':
        if not install_dependencies():
            print_warning("Continue setup without dependencies")
    else:
        print_info("Skipped dependency installation")
        print_info("Run later: pip install -r requirements.txt")
    
    # Step 6: Create test scripts
    print_header("STEP 6: Creating Test Scripts")
    create_test_scripts()
    
    # Step 7: Create documentation
    print_header("STEP 7: Creating Documentation")
    create_readme()
    
    # Step 8: Create run scripts
    print_header("STEP 8: Creating Run Scripts")
    create_run_scripts()
    
    # Summary
    print_header("✅ SETUP COMPLETE!")
    
    print(f"{Colors.GREEN}{Colors.BOLD}Backend API is ready!{Colors.END}\n")
    
    print("📁 Project Structure:")
    print("   ├── main.py              (FastAPI application)")
    print("   ├── app/")
    print("   │   ├── api/routes.py    (API endpoints)")
    print("   │   └── services/        (GESE engine)")
    print("   ├── .env                 (Configuration)")
    print("   ├── requirements.txt     (Dependencies)")
    print("   └── tests/               (Test scripts)")
    
    print("\n🚀 Next Steps:\n")
    
    print("1. Review configuration:")
    print("   → Edit .env file if needed")
    
    print("\n2. If you haven't installed dependencies:")
    print("   → pip install -r requirements.txt")
    
    print("\n3. Copy GESE engine (if not auto-copied):")
    print("   → Copy gese_engine.py to app/services/")
    
    print("\n4. Start the server:")
    if sys.platform == "win32":
        print("   → run_server.bat")
    else:
        print("   → ./run_server.sh")
    print("   OR")
    print("   → python main.py")
    
    print("\n5. Test the API:")
    print("   → Open http://localhost:8000/docs")
    print("   → Run: python test_api.py")
    
    print("\n6. Fix GESE engine (if scan results empty):")
    print("   → Follow FIX_GUIDE.md instructions")
    
    print("\n📖 Documentation:")
    print("   → BACKEND_GUIDE.md - Complete API guide")
    print("   → FIX_GUIDE.md - GESE troubleshooting")
    
    print(f"\n{Colors.CYAN}{'='*70}{Colors.END}")
    print(f"{Colors.BOLD}Happy Coding! 🎯 Let's eliminate judi online!{Colors.END}")
    print(f"{Colors.CYAN}{'='*70}{Colors.END}\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Setup interrupted by user")
    except Exception as e:
        print(f"\n\n❌ Setup failed: {e}")
        import traceback
        traceback.print_exc()
