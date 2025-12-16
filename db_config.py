"""
Database Configuration for Smart Study Hub
Supports both SQLite (development) and MySQL (production/XAMPP)
"""

import os

# Database type: 'sqlite' or 'mysql'
DB_TYPE = os.environ.get('DB_TYPE', 'mysql')  # Default to MySQL

# SQLite Configuration (Development/Backup)
SQLITE_DATABASE = 'database/smartstudyhub.db'

# MySQL Configuration (XAMPP/Production)
MYSQL_CONFIG = {
    'host': os.environ.get('DB_HOST', 'localhost'),
    'port': int(os.environ.get('DB_PORT', '3306')),
    'user': os.environ.get('DB_USER', 'root'),
    # XAMPP default: empty password
    'password': os.environ.get('DB_PASSWORD', ''),
    'database': os.environ.get('DB_NAME', 'smartstudyhub'),
    'charset': 'utf8mb4',
    'collation': 'utf8mb4_unicode_ci',
    'autocommit': True
}

# Get database configuration based on type


def get_db_config():
    """Return database configuration based on DB_TYPE"""
    if DB_TYPE == 'mysql':
        return MYSQL_CONFIG
    else:
        return {'type': 'sqlite', 'database': SQLITE_DATABASE}


# Database connection timeout
DB_TIMEOUT = 30

# Connection pool settings (for MySQL)
POOL_SIZE = 5
MAX_OVERFLOW = 10
