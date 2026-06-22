# JARVIS Setup Script for Windows

Write-Host "Initializing JARVIS AI System..." -ForegroundColor Cyan

# 1. Check for Python
if (!(Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "[-] Python is not installed. Please install Python 3.10+." -ForegroundColor Red
    exit
}

# 2. Check for Docker
if (!(Get-Command docker -ErrorAction SilentlyContinue)) {
    Write-Host "[-] Docker is not installed. Recommended for PostgreSQL, ChromaDB, and n8n." -ForegroundColor Yellow
}

# 3. Initialize Backend
Write-Host "[+] Setting up Backend..." -ForegroundColor Green
cd apps/server
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
cd ../..

# 4. Initialize Frontend
Write-Host "[+] Setting up Frontend..." -ForegroundColor Green
cd apps/desktop
npm install
cd ../..

Write-Host "[+] JARVIS Foundation Ready." -ForegroundColor Cyan
Write-Host "To start the system:" -ForegroundColor White
Write-Host "1. Run 'docker-compose up' in the docker folder" -ForegroundColor White
Write-Host "2. Run 'npm run tauri dev' in apps/desktop" -ForegroundColor White
Write-Host "3. Run 'python main.py' in apps/server" -ForegroundColor White
