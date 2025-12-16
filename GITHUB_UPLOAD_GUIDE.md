# How to Upload Smart Study Hub to GitHub

This guide will walk you through the process of uploading your Smart Study Hub project to GitHub.

## Prerequisites

1. **GitHub Account**: Create an account at https://github.com if you don't have one
2. **Git Installation**: Download and install Git from https://git-scm.com/downloads

## Installation Steps

### 1. Install Git

- Download Git from https://git-scm.com/downloads
- Run the installer with default settings
- Restart your command prompt/terminal after installation

### 2. Configure Git

Open a terminal/command prompt and run:

```
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### 3. Create a GitHub Repository

1. Go to https://github.com
2. Click the "+" icon in the top right corner
3. Select "New repository"
4. Name it "SmartStudyHub" (or any name you prefer)
5. Leave it as Public (or Private if you prefer)
6. **Do NOT initialize with a README**
7. Click "Create repository"

### 4. Upload Your Project

In your terminal, navigate to your project folder:

```
cd C:\Users\Aaryan A S\Desktop\SmartStudyHub
```

Then run these commands:

```
git init
git add .
git commit -m "Initial commit - Smart Study Hub project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/SmartStudyHub.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your actual GitHub username.

## Alternative Method: Using GitHub Desktop

1. Download GitHub Desktop from https://desktop.github.com/
2. Install and sign in with your GitHub account
3. Click "Add" -> "Clone Repository"
4. Choose "Create New Repository"
5. Set the local path to `C:\Users\Aaryan A S\Desktop\SmartStudyHub`
6. Give it a name (e.g., "SmartStudyHub")
7. Click "Create Repository"
8. Click "Publish Repository" to upload to GitHub

## Troubleshooting

If you encounter any issues:

1. Make sure Git is properly installed and accessible from the command line
2. Check that your GitHub credentials are correct
3. Ensure you have internet connectivity
4. Verify the repository name and URL are correct

## Project Overview

Your Smart Study Hub project includes:

- Flask backend with MySQL database integration
- Responsive frontend with HTML/CSS/JavaScript
- Admin panel for content management
- Offline capabilities via Service Workers
- Career guidance with aptitude tests
- Discussion forums
- Study materials and quizzes

The project is ready for production deployment with XAMPP/MySQL.
