"""
Smart Study Hub - Production Server
Uses Waitress WSGI server for production deployment
"""

from waitress import serve
from app import app, init_db

if __name__ == '__main__':
    # Initialize database
    init_db()

    print("=" * 60)
    print("Smart Study Hub - Production Server")
    print("=" * 60)
    print("\nServer starting...")
    print("Access the application at: http://localhost:8080")
    print("Admin Panel: http://localhost:8080/admin")
    print("\nAdmin credentials:")
    print("  Email: admin@smartstudyhub.com")
    print("  Password: admin123")
    print("\nPress Ctrl+C to stop the server")
    print("=" * 60)
    print()

    # Serve the application
    # Port 8080 to avoid conflict with XAMPP (usually on 80/8080)
    # You can change to 5000 or any other available port
    serve(app, host='0.0.0.0', port=8080, threads=4)
