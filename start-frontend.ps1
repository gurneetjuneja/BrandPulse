# BrandPulse Frontend Startup Script
Write-Host "Starting BrandPulse Frontend..." -ForegroundColor Green

cd $PSScriptRoot

# Check if node_modules exists
if (-not (Test-Path "node_modules")) {
    Write-Host "Installing dependencies..." -ForegroundColor Yellow
    npm install
}

Write-Host ""
Write-Host "Starting dev server..." -ForegroundColor Cyan
Write-Host "Frontend will be available at http://localhost:5173" -ForegroundColor Green
Write-Host "Press Ctrl+C to stop" -ForegroundColor Yellow
Write-Host ""

# Start the dev server
npm run dev

