#!/bin/bash
# Quick start script for Restaurant Alert Engine on macOS/Linux

echo ""
echo "================================"
echo "Restaurant Order Alert Engine"
echo "================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    echo "Please install Python 3.8+ from https://www.python.org"
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install/upgrade dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Start the server
echo ""
echo "✓ Starting FastAPI server..."
echo "✓ API will be available at http://localhost:8000"
echo "✓ Interactive docs at http://localhost:8000/docs"
echo "✓ Admin dashboard at index.html"
echo ""
uvicorn main:app --reload
