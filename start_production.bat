@echo off
echo ===================================
echo Smart Study Hub - Production Server
echo ===================================
echo.

echo Installing Waitress production server...
pip install waitress

echo.
echo Starting production server...
echo.

python production_server.py

pause
