@echo off
echo ============================================================
echo Smart Study Hub - MySQL (XAMPP) Setup
echo ============================================================
echo.

echo Step 1: Installing MySQL connector...
pip install mysql-connector-python

echo.
echo Step 2: Setting up MySQL database...
echo.
echo IMPORTANT: Make sure XAMPP MySQL is running!
echo.
echo You have two options to create the database:
echo.
echo OPTION 1 (Recommended): Use phpMyAdmin
echo   1. Open http://localhost/phpmyadmin
echo   2. Click "Import" tab
echo   3. Choose file: database\mysql_schema.sql
echo   4. Click "Go"
echo.
echo OPTION 2: Use MySQL command line
echo   Run: mysql -u root -p ^< database\mysql_schema.sql
echo.

set /p choice="Have you created the database? (y/n): "
if /i "%choice%"=="y" goto migrate

echo.
echo Please create the database first, then run this script again.
pause
exit

:migrate
echo.
echo Step 3: Migrating existing data (if any)...
python migrate_to_mysql.py

echo.
echo ============================================================
echo Setup Complete!
echo ============================================================
echo.
echo Your Smart Study Hub is now configured to use MySQL!
echo.
echo Access phpMyAdmin: http://localhost/phpmyadmin
echo Database name: smartstudyhub
echo.
echo To start the application:
echo   - Development: python app.py
echo   - Production:  python production_server.py
echo.
pause
