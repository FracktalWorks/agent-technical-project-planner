#!/bin/bash
# Agent Technical Project Planner - Automated Setup Script
# Run this script to set up the agent environment from scratch
# Usage: ./setup.sh

echo "============================================"
echo "Setting up: Agent Technical Project Planner"
echo "============================================"
echo ""

# Check Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python3 is not installed"
    echo "Please install Python 3.10+ from https://www.python.org/downloads/"
    exit 1
fi
echo "✓ Found $(python3 --version)"

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip --quiet

# Install requirements
echo "Installing dependencies..."
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt --quiet
    echo "✓ Dependencies installed"
else
    echo "WARNING: requirements.txt not found"
fi

# Copy .env.example to .env if .env doesn't exist
if [ ! -f ".env" ]; then
    if [ -f ".env.example" ]; then
        cp .env.example .env
        echo "✓ Created .env from .env.example"
        echo "  IMPORTANT: Edit .env with your API keys!"
    fi
else
    echo "✓ .env file already exists"
fi

# Create .tmp directory if it doesn't exist
mkdir -p .tmp
echo "✓ Created .tmp directory"

# Check Node.js / npx for the draw.io MCP (diagrams)
echo ""
if command -v node &> /dev/null; then
    echo "✓ Found Node $(node --version) — draw.io MCP can run via 'npx -y @drawio/mcp'"
else
    echo "⚠ Node.js not found — needed for the draw.io diagram MCP."
    echo "  Install Node 18+ from https://nodejs.org/ then see .github/MCP_SETUP.md"
fi

echo ""
echo "============================================"
echo "✓ SETUP COMPLETE!"
echo "============================================"
echo ""
echo "Next steps:"
echo "  1. Edit .env with your API keys (all optional)"
echo "  2. Open this folder in VS Code (or Claude Code)"
echo "  3. Set up the draw.io MCP for diagrams — see .github/MCP_SETUP.md"
echo "  4. Select 'Agent Technical Project Planner' from the Copilot Chat agent dropdown"
echo ""
echo "To activate the environment manually:"
echo "  source .venv/bin/activate"
echo ""
