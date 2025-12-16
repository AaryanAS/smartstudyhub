"""
WSGI configuration for Smart Study Hub
Use this file to run with Apache mod_wsgi or other WSGI servers
"""

from app import init_db
from app import app as application
import sys
import os

# Add your project directory to the Python path
project_home = os.path.dirname(__file__)
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Import the Flask application

# Initialize database
init_db()

# For debugging (remove in production)
if __name__ == "__main__":
    application.run()
