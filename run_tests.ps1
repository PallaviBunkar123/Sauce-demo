# Simple one-command test run with HTML report + screenshots
$ErrorActionPreference = "Stop"

if (-not (Test-Path "venv\Scripts\activate.ps1")) {
    Write-Host "Creating virtual environment..."
    python -m venv venv
}

& .\venv\Scripts\Activate.ps1
pip install -q -r requirements.txt
pytest

Write-Host ""
Write-Host "Done."
Write-Host "  HTML report : reports\report.html"
Write-Host "  Screenshots : screenshots\"
