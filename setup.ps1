# Agent Technical Project Planner - Automated Setup Script
# Run this script to set up the agent environment from scratch
# Usage: .\setup.ps1

Write-Host "============================================" -ForegroundColor Cyan
Write-Host "Setting up: Agent Technical Project Planner" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# Check Python is installed
$pythonVersion = python --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python 3.10+ from https://www.python.org/downloads/" -ForegroundColor Yellow
    exit 1
}
Write-Host "âœ“ Found $pythonVersion" -ForegroundColor Green

# Create virtual environment if it doesn't exist
if (-not (Test-Path ".venv")) {
    Write-Host "Creating virtual environment..." -ForegroundColor Yellow
    python -m venv .venv
    if ($LASTEXITCODE -ne 0) {
        Write-Host "ERROR: Failed to create virtual environment" -ForegroundColor Red
        exit 1
    }
    Write-Host "âœ“ Virtual environment created" -ForegroundColor Green
} else {
    Write-Host "âœ“ Virtual environment already exists" -ForegroundColor Green
}

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& .\.venv\Scripts\Activate.ps1

# Upgrade pip
Write-Host "Upgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip --quiet

# Install requirements
Write-Host "Installing dependencies..." -ForegroundColor Yellow
if (Test-Path "requirements.txt") {
    pip install -r requirements.txt --quiet
    if ($LASTEXITCODE -ne 0) {
        Write-Host "ERROR: Failed to install requirements" -ForegroundColor Red
        exit 1
    }
    Write-Host "âœ“ Dependencies installed" -ForegroundColor Green
} else {
    Write-Host "WARNING: requirements.txt not found" -ForegroundColor Yellow
}

# Copy .env.example to .env if .env doesn't exist
if (-not (Test-Path ".env")) {
    if (Test-Path ".env.example") {
        Copy-Item ".env.example" ".env"
        Write-Host "âœ“ Created .env from .env.example" -ForegroundColor Green
        Write-Host "  IMPORTANT: Edit .env with your API keys!" -ForegroundColor Yellow
    }
} else {
    Write-Host "âœ“ .env file already exists" -ForegroundColor Green
}

# Create .tmp directory if it doesn't exist
if (-not (Test-Path ".tmp")) {
    New-Item -ItemType Directory -Path ".tmp" | Out-Null
    Write-Host "âœ“ Created .tmp directory" -ForegroundColor Green
}

# Check Node.js / npx for the draw.io MCP (diagrams)
Write-Host ""
$nodeVersion = node --version 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "âœ“ Found Node $nodeVersion - draw.io MCP can run via 'npx -y @drawio/mcp'" -ForegroundColor Green
} else {
    Write-Host "! Node.js not found - needed for the draw.io diagram MCP." -ForegroundColor Yellow
    Write-Host "  Install Node 18+ from https://nodejs.org/ then see .github/MCP_SETUP.md" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "âœ“ SETUP COMPLETE!" -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next steps:" -ForegroundColor White
Write-Host "  1. Edit .env with your API keys (all optional)" -ForegroundColor White
Write-Host "  2. Open this folder in VS Code (or Claude Code)" -ForegroundColor White
Write-Host "  3. Set up the draw.io MCP for diagrams - see .github/MCP_SETUP.md" -ForegroundColor White
Write-Host "  4. Select 'Agent Technical Project Planner' from the Copilot Chat agent dropdown" -ForegroundColor White
Write-Host ""
Write-Host "To activate the environment manually:" -ForegroundColor Gray
Write-Host "  .\.venv\Scripts\Activate.ps1" -ForegroundColor Gray
Write-Host ""
