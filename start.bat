@echo off
echo ===================================
echo Smart Study Hub - Quick Start
echo ===================================
echo.

echo Checking Python installation...
python --version
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7 or higher
    pause
    exit /b 1
)

echo.
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Initializing database and seeding sample data...
python seed_data.py

echo.
echo ===================================
echo Starting Smart Study Hub...
echo ===================================
echo.
echo The application will be available at:
echo http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.

python app.py

pause
