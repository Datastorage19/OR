Write-Host "🛑 Stopping TBR Logistics Backend Server..." -ForegroundColor Yellow
Write-Host ""

# Find and kill processes using port 8000
$portProcesses = Get-NetTCPConnection -LocalPort 8000 -ErrorAction SilentlyContinue | Select-Object -ExpandProperty OwningProcess -Unique

if ($portProcesses) {
    Write-Host "Found processes using port 8000:" -ForegroundColor Cyan
    foreach ($pid in $portProcesses) {
        $process = Get-Process -Id $pid -ErrorAction SilentlyContinue
        if ($process) {
            Write-Host "  - PID: $pid, Name: $($process.ProcessName)" -ForegroundColor Yellow
            try {
                Stop-Process -Id $pid -Force
                Write-Host "    ✓ Stopped successfully" -ForegroundColor Green
            } catch {
                Write-Host "    ✗ Could not stop process" -ForegroundColor Red
            }
        }
    }
    Write-Host ""
    Write-Host "✅ Server stopped" -ForegroundColor Green
} else {
    Write-Host "No processes found on port 8000" -ForegroundColor Yellow
    Write-Host "Server is not running" -ForegroundColor Yellow
}

Write-Host ""
pause

