@echo off
echo Starting TBR Logistics Backend Server...
echo.
echo Make sure you have installed Python dependencies:
echo   pip install -r requirements.txt
echo.
cd /d "%~dp0"

REM Override DATABASE_URL to use SQLite for local development
set DATABASE_URL=sqlite:///./data/logistics.db
echo Using SQLite database for local development
echo.

REM Create data directory if it doesn't exist
if not exist "data" mkdir data

echo.
echo Starting server on http://localhost:8000...
echo Press Ctrl+C to stop the server
echo.
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
pause

