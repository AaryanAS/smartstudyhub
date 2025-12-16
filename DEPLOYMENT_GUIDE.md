# Smart Study Hub - Deployment Guide

## 🚀 Running Smart Study Hub on Production Server

Smart Study Hub is a Python Flask application. Since XAMPP is designed for PHP applications, here are your options:

---

## ✅ **Recommended: Use Waitress (Production WSGI Server)**

### Quick Start

1. **Install Waitress** (if not already installed):
   ```bash
   pip install waitress
   ```

2. **Run Production Server**:
   ```bash
   python production_server.py
   ```
   
   **Or simply double-click**: `start_production.bat`

3. **Access Application**:
   - Homepage: http://localhost:8080
   - Admin Panel: http://localhost:8080/admin
   - Admin Login: `admin@smartstudyhub.com` / `admin123`

### Server Configuration

The production server runs on **port 8080** by default to avoid conflicts with XAMPP.

**To change the port**, edit `production_server.py`:
```python
serve(app, host='0.0.0.0', port=YOUR_PORT, threads=4)
```

### Running Alongside XAMPP

Smart Study Hub (Python) and XAMPP (PHP) can run simultaneously:
- **XAMPP**: Uses ports 80 (HTTP) and 443 (HTTPS)
- **Smart Study Hub**: Uses port 8080 (or your custom port)

**No conflicts!** Both can run at the same time.

---

## 🔧 **Alternative: Configure XAMPP with mod_wsgi**

If you specifically want to run through XAMPP's Apache:

### Prerequisites
1. Python 3.8+ installed
2. XAMPP installed
3. mod_wsgi module for Apache

### Steps

#### 1. Install mod_wsgi
```bash
pip install mod_wsgi
mod_wsgi-express module-config
```

This will output configuration lines like:
```
LoadFile "C:/path/to/python38.dll"
LoadModule wsgi_module "C:/path/to/mod_wsgi.so"
```

#### 2. Configure Apache

Add to `C:\xampp\apache\conf\httpd.conf`:

```apache
# Load mod_wsgi
LoadFile "C:/Users/YourUsername/AppData/Local/Programs/Python/Python38/python38.dll"
LoadModule wsgi_module "C:/path/to/mod_wsgi.cp38-win_amd64.pyd"

# Smart Study Hub Configuration
WSGIScriptAlias /studyhub "C:/Users/Aaryan A S/Desktop/SmartStudyHub/wsgi.py"

<Directory "C:/Users/Aaryan A S/Desktop/SmartStudyHub">
    <Files wsgi.py>
        Require all granted
    </Files>
</Directory>
```

#### 3. Create WSGI Script

Already included as `wsgi.py` in your project.

#### 4. Restart Apache

Use XAMPP Control Panel to restart Apache.

#### 5. Access Application

Visit: http://localhost/studyhub

---

## 🌐 **Option 3: Use Different Port (No XAMPP Conflict)**

### Keep Using Flask Development Server

Current setup (already working):
```bash
python app.py
```
Runs on: http://localhost:5000

This works perfectly alongside XAMPP!

---

## 📊 **Comparison Table**

| Method | Pros | Cons | Recommended For |
|--------|------|------|-----------------|
| **Waitress** | ✅ Production-ready<br>✅ Easy setup<br>✅ No XAMPP needed | ❌ Separate server | **Best choice for production** |
| **mod_wsgi + XAMPP** | ✅ Integrated with Apache<br>✅ Single server | ❌ Complex setup<br>❌ Windows compatibility issues | Advanced users only |
| **Flask Dev Server** | ✅ Simplest<br>✅ Works now | ❌ Not for production<br>❌ Debug mode | Development only |

---

## 🎯 **Recommended Setup**

### For Production/Live Use:
```bash
python production_server.py
```
or
```bash
start_production.bat
```

### For Development:
```bash
python app.py
```

---

## 🔒 **Production Checklist**

Before deploying to production:

- [ ] Change secret key in `app.py`:
  ```python
  app.secret_key = 'your-very-secure-random-key-here'
  ```

- [ ] Set debug to False (already done in production_server.py)

- [ ] Configure firewall to allow port 8080

- [ ] Set up SSL/HTTPS (optional but recommended)

- [ ] Configure database backups

- [ ] Change admin password after first login

---

## 🌍 **Making It Accessible Online**

### Option 1: Port Forwarding
1. Configure router to forward port 8080 to your computer
2. Access via: `http://YOUR_PUBLIC_IP:8080`

### Option 2: Use Ngrok (Quick Testing)
```bash
ngrok http 8080
```
Get a public URL instantly!

### Option 3: Deploy to Cloud
- **Heroku**: Free tier available
- **PythonAnywhere**: Free Python hosting
- **AWS/Azure**: Scalable hosting
- **Replit**: Quick deployment

---

## 🆘 **Troubleshooting**

### Port Already in Use
Change port in `production_server.py`:
```python
serve(app, host='0.0.0.0', port=9090, threads=4)  # Use 9090 instead
```

### Waitress Not Found
```bash
pip install waitress
```

### Database Errors
```bash
python seed_data.py
```

### Permission Denied (Windows)
Run Command Prompt as Administrator

---

## 📝 **Summary**

**Easiest Solution**: 
1. Double-click `start_production.bat`
2. Access http://localhost:8080
3. Done! ✅

Your Smart Study Hub is now running on a production-ready server that can handle multiple users efficiently!

---

## 🔗 **Quick Links**

- Development Server: `python app.py` → http://localhost:5000
- Production Server: `python production_server.py` → http://localhost:8080
- Admin Panel: http://localhost:8080/admin
- Admin Login: admin@smartstudyhub.com / admin123
