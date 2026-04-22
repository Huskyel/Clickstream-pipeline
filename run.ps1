param (
    [Parameter(Mandatory=$true)]
    [string]$action
)

switch ($action) {
    "install" { pip install -r requirements.txt }
    "format"  { ruff format . }
    "lint"    { ruff check . }
    "up"      { docker-compose up --build -d }
    "down"    { docker-compose down }
    "run"     { python generator.py }
    default   { Write-Host "Dostępne opcje: install, format, lint, up, down, run" -ForegroundColor Yellow }
}