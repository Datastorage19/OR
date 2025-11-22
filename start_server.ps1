Write-Host "Starting TBR Logistics Backend Server..." -ForegroundColor Green
Write-Host ""
Write-Host "Make sure you have installed Python dependencies:" -ForegroundColor Yellow
Write-Host "  pip install -r requirements.txt" -ForegroundColor Yellow
Write-Host ""

# Change to script directory
Set-Location $PSScriptRoot

# Override DATABASE_URL to use SQLite for local development
# (Ignore PostgreSQL environment variable if it exists)
$env:DATABASE_URL = "sqlite:///./data/logistics.db"
Write-Host "Using SQLite database for local development" -ForegroundColor Cyan
Write-Host ""

# Check if Python is available
try {
    $pythonVersion = python --version 2>&1
    Write-Host "Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "Error: Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python from https://www.python.org/" -ForegroundColor Yellow
    pause
    exit 1
}

# Check if uvicorn is installed
try {
    python -c "import uvicorn" 2>&1 | Out-Null
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Error: uvicorn is not installed" -ForegroundColor Red
        Write-Host "Please run: pip install -r requirements.txt" -ForegroundColor Yellow
        pause
        exit 1
    }
} catch {
    Write-Host "Error: uvicorn is not installed" -ForegroundColor Red
    Write-Host "Please run: pip install -r requirements.txt" -ForegroundColor Yellow
    pause
    exit 1
}

# Create data directory if it doesn't exist
if (-not (Test-Path "data")) {
    New-Item -ItemType Directory -Path "data" | Out-Null
    Write-Host "Created data directory" -ForegroundColor Green
}

Write-Host "Starting server on http://localhost:8000..." -ForegroundColor Cyan
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host ""

# Start the server
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
