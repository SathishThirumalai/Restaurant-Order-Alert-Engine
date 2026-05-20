@echo off
REM Quick start script for Restaurant Alert Engine on Windows

echo.
echo ================================
echo Restaurant Order Alert Engine
echo ================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org
    exit /b 1
)

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install/upgrade dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM Start the server
echo.
echo ✓ Starting FastAPI server...
echo ✓ API will be available at http://localhost:8000
echo ✓ Interactive docs at http://localhost:8000/docs
echo ✓ Admin dashboard at index.html
echo.
uvicorn main:app --reload
