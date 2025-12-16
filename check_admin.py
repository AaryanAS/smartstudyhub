"""
Check MySQL Database - Admin User
"""
import mysql.connector
from db_config import MYSQL_CONFIG

try:
    # Connect to MySQL
    conn = mysql.connector.connect(**MYSQL_CONFIG)
    cursor = conn.cursor()

    print("=" * 60)
    print("MySQL Database - Admin User Check")
    print("=" * 60)
    print()

    # Check if database exists
    cursor.execute("SELECT DATABASE()")
    db = cursor.fetchone()
    print(f"Connected to database: {db[0]}")
    print()

    # Check if users table exists
    cursor.execute("SHOW TABLES LIKE 'users'")
    if cursor.fetchone():
        print("✓ Users table exists")

        # Check all admin users
        cursor.execute(
            "SELECT id, username, email, is_admin FROM users WHERE is_admin = 1")
        admins = cursor.fetchall()

        if admins:
            print(f"\nFound {len(admins)} admin user(s):")
            for admin in admins:
                print(f"  ID: {admin[0]}")
                print(f"  Username: {admin[1]}")
                print(f"  Email: {admin[2]}")
                print(f"  Is Admin: {admin[3]}")
                print()
        else:
            print("\n✗ No admin users found!")
            print("\nCreating admin user...")

            from werkzeug.security import generate_password_hash
            password_hash = generate_password_hash('admin123')

            cursor.execute(
                "INSERT INTO users (username, email, password_hash, grade, is_admin) VALUES (%s, %s, %s, %s, %s)",
                ('admin', 'admin@smartstudyhub.com', password_hash, 10, 1)
            )
            conn.commit()
            print("✓ Admin user created!")
            print("  Email: admin@smartstudyhub.com")
            print("  Password: admin123")

        # Check total users
        cursor.execute("SELECT COUNT(*) FROM users")
        total = cursor.fetchone()[0]
        print(f"\nTotal users in database: {total}")

    else:
        print("✗ Users table does not exist!")
        print("\nPlease run: database/mysql_schema.sql in phpMyAdmin")

    conn.close()

    print()
    print("=" * 60)

except mysql.connector.Error as e:
    print(f"✗ MySQL Error: {e}")
    print("\nMake sure:")
    print("1. XAMPP MySQL is running")
    print("2. Database 'smartstudyhub' exists")
    print("3. Run setup: database/mysql_schema.sql")
except Exception as e:
    print(f"✗ Error: {e}")
