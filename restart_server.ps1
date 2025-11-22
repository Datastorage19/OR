Write-Host "🔄 Restarting TBR Logistics Backend Server..." -ForegroundColor Yellow
Write-Host ""

# Change to script directory
Set-Location $PSScriptRoot

# Find and kill processes using port 8000
Write-Host "Checking for processes on port 8000..." -ForegroundColor Cyan
try {
    $portProcesses = Get-NetTCPConnection -LocalPort 8000 -ErrorAction SilentlyContinue | Select-Object -ExpandProperty OwningProcess -Unique
    
    if ($portProcesses) {
        Write-Host "Found processes using port 8000, stopping them..." -ForegroundColor Yellow
        foreach ($pid in $portProcesses) {
            try {
                Stop-Process -Id $pid -Force -ErrorAction SilentlyContinue
                Write-Host "  ✓ Stopped process $pid" -ForegroundColor Green
            } catch {
                Write-Host "  ✗ Could not stop process $pid" -ForegroundColor Red
            }
        }
        Start-Sleep -Seconds 2
    } else {
        Write-Host "No processes found on port 8000" -ForegroundColor Green
    }
} catch {
    Write-Host "Could not check port 8000 (may require admin rights)" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "Starting new server..." -ForegroundColor Cyan
Write-Host ""

# Override DATABASE_URL to use SQLite for local development
$env:DATABASE_URL = "sqlite:///./data/logistics.db"

# Create data directory if it doesn't exist
if (-not (Test-Path "data")) {
    New-Item -ItemType Directory -Path "data" | Out-Null
}

# Start the server
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

