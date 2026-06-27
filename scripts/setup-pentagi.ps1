# Downloads and prepares the PentAGI installer for JARVIS cybersecurity integration.
# PentAGI runs as a separate Docker stack — it is not bundled into JARVES docker-compose.

$ErrorActionPreference = "Stop"

$installDir = Join-Path $env:USERPROFILE "pentagi"
$zipPath = Join-Path $installDir "installer.zip"
$downloadUrl = "https://pentagi.com/downloads/windows/amd64/installer-latest.zip"

Write-Host "JARVIS PentAGI Setup" -ForegroundColor Cyan
Write-Host "====================" -ForegroundColor Cyan
Write-Host ""

if (-not (Get-Command docker -ErrorAction SilentlyContinue)) {
    Write-Host "Docker is required. Install Docker Desktop and ensure it is running." -ForegroundColor Red
    exit 1
}

New-Item -ItemType Directory -Force -Path $installDir | Out-Null

Write-Host "Downloading PentAGI installer to $installDir ..."
Invoke-WebRequest -Uri $downloadUrl -OutFile $zipPath -UseBasicParsing

Write-Host "Extracting..."
Expand-Archive -Path $zipPath -DestinationPath $installDir -Force

$installer = Get-ChildItem -Path $installDir -Filter "installer*.exe" -Recurse | Select-Object -First 1
if (-not $installer) {
    Write-Host "Installer executable not found after extract. Run the installer manually from $installDir" -ForegroundColor Yellow
    exit 1
}

Write-Host ""
Write-Host "Next steps:" -ForegroundColor Green
Write-Host "  1. Run: $($installer.FullName)"
Write-Host "  2. Choose Ollama as LLM provider (host: http://host.docker.internal:11434)"
Write-Host "  3. After PentAGI starts, open https://localhost:8443"
Write-Host "  4. Settings -> PentAGI API -> Create Token"
Write-Host "  5. Add token to d:\JARVES\apps\server\.env as PENTAGI_API_TOKEN"
Write-Host "  6. Restart JARVIS backend and test: curl http://localhost:8000/api/pentagi/status"
Write-Host ""
Write-Host "Only use PentAGI on systems you own or have written permission to test." -ForegroundColor Yellow
