# Smart Study Hub - Offline Education Platform

## 🎓 Project Overview

Smart Study Hub is an offline-first educational platform designed to bridge the educational gap for students in semi-urban and rural areas (Class 5-10) by providing a lightweight and accessible learning platform that works even with limited or unstable internet connectivity.

## ✨ Key Features

- **📚 Study Materials**: Access comprehensive study materials for all subjects (Mathematics, Science, English, Social Studies)
- **📝 Interactive Quizzes**: Test knowledge with subject-wise quizzes and instant results
- **💬 Discussion Forum**: Connect with peers, ask questions, and share knowledge
- **🎯 Career Guidance**: Explore different career paths and plan for the future
- **📱 Offline-First**: Works seamlessly without internet using Service Workers and local caching
- **🔐 User Authentication**: Secure registration and login system
- **📊 Grade-Based Content**: Personalized content for grades 5-10

## 🛠️ Technology Stack

### Frontend

- HTML5, CSS3, JavaScript (Vanilla)
- Service Workers for offline functionality
- IndexedDB for local data storage
- Progressive Web App (PWA) capabilities

### Backend

- Python Flask framework
- SQLite database
- RESTful API endpoints

## 📋 Prerequisites

- Python 3.7 or higher
- pip (Python package manager)
- Modern web browser (Chrome, Firefox, Edge, Safari)

## 🚀 Installation & Setup

### 1. Clone or Download the Project

```bash
cd SmartStudyHub
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Initialize Database

The database will be automatically created when you first run the application.

### 4. (Optional) Seed Sample Data

```bash
python seed_data.py
```

### 5. Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## 📁 Project Structure

```
SmartStudyHub/
│
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── seed_data.py               # Sample data seeding script
│
├── database/                  # SQLite database storage
│   └── smartstudyhub.db      # Database file (auto-created)
│
├── templates/                 # HTML templates
│   ├── base.html             # Base template
│   ├── index.html            # Home page
│   ├── login.html            # Login page
│   ├── register.html         # Registration page
│   ├── study_materials.html  # Study materials page
│   ├── quizzes.html          # Quizzes page
│   ├── discussions.html      # Discussion forum
│   ├── discussion_detail.html # Discussion detail page
│   └── career_guidance.html  # Career guidance page
│
└── static/                    # Static files
    ├── css/
    │   └── style.css         # Main stylesheet
    ├── js/
    │   ├── main.js           # Main JavaScript
    │   └── sw.js             # Service Worker
    ├── images/               # Image assets
    └── manifest.json         # PWA manifest
```

## 💾 Database Schema

### Users Table

- id, username, email, password_hash, grade, created_at

### Study Materials Table

- id, title, subject, grade, content, file_path, created_at

### Quizzes Table

- id, title, subject, grade, questions (JSON), created_at

### Discussions Table

- id, user_id, title, content, subject, created_at

### Discussion Replies Table

- id, discussion_id, user_id, content, created_at

### Career Guidance Table

- id, title, category, content, requirements, created_at

## 🔌 Offline Functionality

The platform uses Service Workers to provide offline capabilities:

1. **Static Asset Caching**: CSS, JavaScript, and HTML pages are cached
2. **API Response Caching**: Study materials, quizzes, and discussions are cached
3. **Background Sync**: Pending actions sync when connection is restored
4. **IndexedDB Storage**: Local data persistence for offline access

## 🎯 Usage Guide

### For Students

1. **Register**: Create an account with your grade level
2. **Login**: Access the platform with your credentials
3. **Browse Study Materials**: Filter by grade and subject
4. **Take Quizzes**: Test your knowledge and see instant results
5. **Participate in Discussions**: Ask questions and help peers
6. **Explore Careers**: Learn about different career paths

### Admin/Teacher Features (Future Enhancement)

- Upload new study materials
- Create custom quizzes
- Moderate discussions
- View student progress

## 🔒 Security Features

- Password hashing using Werkzeug security
- Session-based authentication
- SQL injection prevention through parameterized queries
- XSS protection through template escaping

## 🌐 Browser Compatibility

- Chrome/Edge: Full support
- Firefox: Full support
- Safari: Full support
- Opera: Full support

## 📱 Mobile Application (Future Roadmap)

- Native Android app using React Native or Flutter
- iOS application
- Push notifications for new content
- Enhanced offline capabilities

## 🤖 AI Features (Future Roadmap)

- Personalized learning recommendations
- AI-powered doubt resolution
- Adaptive quiz difficulty
- Learning path suggestions

## 🤝 Contributing

This is an educational project. Contributions, suggestions, and improvements are welcome!

## 📝 License

This project is created for educational purposes.

## 👥 Target Audience

- Students: Class 5-10 in semi-urban and rural areas
- Age Group: 10-16 years
- Focus: Students with limited internet connectivity

## 🎨 Design Philosophy

- **Simple & Clean**: Easy-to-use interface
- **Lightweight**: Minimal bandwidth usage
- **Responsive**: Works on all devices
- **Accessible**: Color-blind friendly, readable fonts

## 🔧 Configuration

### Flask Configuration

- Debug mode: Enabled (disable in production)
- Secret key: Change in production
- Database: SQLite (consider PostgreSQL for production)

### Service Worker Configuration

- Cache name: Update version in sw.js for new releases
- Cache strategy: Cache-first with network fallback

## 📊 Performance

- Page load time: < 2 seconds
- Offline availability: Full functionality
- Database queries: Optimized with indexes
- Asset size: Minimal for low bandwidth areas

## 🐛 Troubleshooting

### Database Issues

```bash
# Delete and recreate database
rm database/smartstudyhub.db
python app.py
```

### Service Worker Issues

```javascript
// Unregister service worker in browser console
navigator.serviceWorker.getRegistrations().then(function (registrations) {
  for (let registration of registrations) {
    registration.unregister();
  }
});
```

### Clear Browser Cache

- Chrome: Ctrl+Shift+Delete
- Firefox: Ctrl+Shift+Delete
- Edge: Ctrl+Shift+Delete

## 📧 Support

For issues or questions, please create an issue in the repository.

## 🌟 Acknowledgments

This project aims to bridge the digital divide and make quality education accessible to all students, regardless of their internet connectivity.

---

**Made with ❤️ for students in semi-urban and rural areas**
