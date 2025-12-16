# Smart Study Hub - Complete Setup Guide

## 📋 Quick Start (Windows)

### Option 1: Use the Automated Script

1. Double-click `start.bat`
2. Wait for dependencies to install
3. The application will start automatically
4. Open your browser to `http://localhost:5000`

### Option 2: Manual Setup

#### Step 1: Install Python

- Download Python 3.7+ from [python.org](https://www.python.org/downloads/)
- During installation, check "Add Python to PATH"

#### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

#### Step 3: Initialize Database with Sample Data

```bash
python seed_data.py
```

#### Step 4: Run the Application

```bash
python app.py
```

#### Step 5: Access the Application

Open your browser and navigate to:

```
http://localhost:5000
```

## 🎓 First Time Use

### Create a Test Account

1. Click "Register" in the navigation menu
2. Fill in the registration form:
   - Username: `testuser`
   - Email: `test@example.com`
   - Password: `password123`
   - Grade: Select your grade (5-10)
3. Click "Register"
4. Login with your credentials

### Explore Features

#### Study Materials

1. Navigate to "Study Materials"
2. Filter by grade and subject
3. View comprehensive learning content

#### Take Quizzes

1. Go to "Quizzes"
2. Select your grade
3. Click "Start Quiz" on any quiz
4. Answer questions and see your results

#### Join Discussions

1. Visit "Discussions"
2. Login first if not already logged in
3. Click "+ New Discussion"
4. Share your questions or knowledge

#### Career Guidance

1. Navigate to "Career Guidance"
2. Filter by category
3. Explore different career paths

## 🔌 Testing Offline Functionality

### Enable Offline Mode

1. Open the application in your browser
2. Open Developer Tools (F12)
3. Go to "Application" tab (Chrome) or "Storage" tab (Firefox)
4. Find "Service Workers" section
5. Check "Offline" checkbox
6. Refresh the page - it should still work!

### Alternative Method

1. Disconnect from internet
2. Try navigating the site
3. The cached pages and data should still be accessible

## 🗄️ Database Management

### View Database

You can use SQLite browser tools to view the database:

- [DB Browser for SQLite](https://sqlitebrowser.org/)
- Location: `database/smartstudyhub.db`

### Reset Database

```bash
# Delete the database file
rm database/smartstudyhub.db  # On Linux/Mac
del database\smartstudyhub.db  # On Windows

# Restart the app - it will recreate the database
python app.py

# Re-seed sample data
python seed_data.py
```

## 🎨 Customization

### Change Theme Colors

Edit `static/css/style.css`:

```css
:root {
  --primary-color: #4caf50; /* Change this */
  --secondary-color: #2196f3; /* And this */
}
```

### Add New Study Materials

1. Login to the database
2. Insert into `study_materials` table
3. Or create an admin panel (future enhancement)

### Modify Quiz Questions

Edit `seed_data.py` and re-run the seed script

## 🔧 Troubleshooting

### Port Already in Use

If port 5000 is busy, edit `app.py`:

```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change port
```

### Module Not Found Error

```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### Database Locked Error

- Close all connections to the database
- Restart the application
- Check if another process is using the database file

### Service Worker Not Updating

1. Open Developer Tools
2. Go to Application > Service Workers
3. Click "Unregister"
4. Hard reload the page (Ctrl+Shift+R)

## 📱 Progressive Web App (PWA)

### Install as Desktop App

1. Open the site in Chrome/Edge
2. Click the install icon in the address bar
3. Or go to Settings > Install Smart Study Hub
4. The app will open in a standalone window

### Mobile Installation

1. Open the site in mobile browser
2. Tap "Add to Home Screen"
3. The app will appear like a native app

## 🚀 Production Deployment

### Important Changes for Production

1. **Change Secret Key**

   - Edit `app.py`
   - Set a strong random secret key

   ```python
   app.secret_key = 'your-very-long-random-secret-key-here'
   ```

2. **Disable Debug Mode**

   ```python
   app.run(debug=False, host='0.0.0.0', port=5000)
   ```

3. **Use Production Server**

   ```bash
   pip install gunicorn  # For Linux/Mac
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

4. **Setup HTTPS**

   - Use Let's Encrypt for free SSL certificates
   - Configure reverse proxy (Nginx/Apache)

5. **Use Production Database**
   - Consider PostgreSQL instead of SQLite
   - Set up regular backups

## 📊 Performance Optimization

### Enable Caching

- Service Worker caches assets automatically
- Configure cache expiration in `sw.js`

### Optimize Images

- Compress images before uploading
- Use appropriate formats (WebP for modern browsers)

### Minify Assets

```bash
# Install minification tools
npm install -g csso-cli uglify-js html-minifier

# Minify CSS
csso static/css/style.css -o static/css/style.min.css

# Minify JavaScript
uglifyjs static/js/main.js -o static/js/main.min.js
```

## 🔐 Security Checklist

- [x] Password hashing (Werkzeug)
- [x] SQL injection protection (parameterized queries)
- [x] XSS protection (template escaping)
- [ ] CSRF protection (add in production)
- [ ] Rate limiting (add in production)
- [ ] HTTPS enforcement (add in production)

## 📝 Development Tips

### Adding New Features

1. Create new route in `app.py`
2. Add corresponding template in `templates/`
3. Update navigation in `base.html`
4. Add styling in `style.css`
5. Test offline functionality

### Database Schema Changes

1. Create migration script
2. Backup existing data
3. Apply changes
4. Test thoroughly

## 🤝 Getting Help

### Common Issues

1. Check the troubleshooting section above
2. Review error messages in terminal
3. Check browser console for JavaScript errors
4. Verify database connections

### Resources

- Flask Documentation: https://flask.palletsprojects.com/
- Service Workers: https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API
- PWA Guide: https://web.dev/progressive-web-apps/

## 🎯 Next Steps

After basic setup:

1. Explore all features
2. Create test accounts with different grades
3. Add your own study materials
4. Customize the design
5. Test offline functionality thoroughly
6. Consider mobile app development (future)

---

**Happy Learning! 🎓**
