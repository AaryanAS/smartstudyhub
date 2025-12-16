@echo off
echo Smart Study Hub - GitHub Upload Helper
echo ======================================

echo This script will help you upload your project to GitHub.
echo Please make sure you have Git installed and a GitHub account.
echo.

echo Instructions:
echo 1. Create a new repository on GitHub (do NOT initialize with README)
echo 2. Replace YOUR_USERNAME in the commands below with your GitHub username
echo 3. Replace REPO_NAME with your repository name
echo.

echo Manual commands to run:
echo ========================
echo git init
echo git add .
echo git commit -m "Initial commit - Smart Study Hub project"
echo git branch -M main
echo git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
echo git push -u origin main
echo.

echo Alternative: Use GitHub Desktop
echo ==============================
echo 1. Download GitHub Desktop from https://desktop.github.com/
echo 2. Clone this folder as a new repository
echo 3. Publish to GitHub
echo.

pause