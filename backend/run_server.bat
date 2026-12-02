@echo off
echo ======================================
echo Starting Gambling Slayer API Server
echo ======================================
echo.

REM Activate virtual environment
call venv\Scripts\activate

REM Run server
python main.py

pause
