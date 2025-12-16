"""
Debug Admin Login - Check Database Directly
"""
import mysql.connector
from db_config import MYSQL_CONFIG
from werkzeug.security import check_password_hash, generate_password_hash

print("=" * 60)
print("Debug Admin Login - Database Check")
print("=" * 60)
print()

try:
    # Connect to MySQL
    conn = mysql.connector.connect(**MYSQL_CONFIG)
    cursor = conn.cursor()

    print("1. Checking database connection...")
    cursor.execute("SELECT DATABASE()")
    db = cursor.fetchone()
    print(f"   Connected to: {db[0]}")

    print("\n2. Checking users table...")
    cursor.execute("SELECT COUNT(*) FROM users")
    count = cursor.fetchone()[0]
    print(f"   Total users: {count}")

    print("\n3. Checking admin user...")
    cursor.execute("SELECT id, username, email, password_hash, is_admin FROM users WHERE email = %s",
                   ("admin@smartstudyhub.com",))
    user = cursor.fetchone()

    if user:
        print("   Admin user found:")
        print(f"     ID: {user[0]}")
        print(f"     Username: {user[1]}")
        print(f"     Email: {user[2]}")
        print(f"     Is Admin: {user[4]}")
        print(f"     Password Hash: {user[3][:50]}...")

        print("\n4. Testing password verification...")
        password_correct = check_password_hash(user[3], "admin123")
        print(f"   Password 'admin123' is correct: {password_correct}")

        # Test wrong password
        password_wrong = check_password_hash(user[3], "wrongpassword")
        print(f"   Password 'wrongpassword' is correct: {password_wrong}")

    else:
        print("   ✗ Admin user NOT found!")
        print("\n   Creating admin user...")

        # Create admin user
        password_hash = generate_password_hash('admin123')
        cursor.execute(
            "INSERT INTO users (username, email, password_hash, grade, is_admin) VALUES (%s, %s, %s, %s, %s)",
            ('admin', 'admin@smartstudyhub.com', password_hash, 10, 1)
        )
        conn.commit()
        print("   ✓ Admin user created successfully!")

    conn.close()

except Exception as e:
    print(f"✗ Error: {e}")

print()
print("=" * 60)
