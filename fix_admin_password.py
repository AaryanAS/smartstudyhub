"""
Fix Admin User Password
"""
import mysql.connector
from db_config import MYSQL_CONFIG
from werkzeug.security import generate_password_hash

print("=" * 60)
print("Fixing Admin User Password")
print("=" * 60)
print()

try:
    # Connect to MySQL
    conn = mysql.connector.connect(**MYSQL_CONFIG)
    cursor = conn.cursor()

    print("1. Generating new password hash...")
    new_password_hash = generate_password_hash('admin123')
    print(f"   New hash: {new_password_hash[:50]}...")

    print("\n2. Updating admin user password...")
    cursor.execute(
        "UPDATE users SET password_hash = %s WHERE email = %s",
        (new_password_hash, 'admin@smartstudyhub.com')
    )
    conn.commit()

    affected_rows = cursor.rowcount
    if affected_rows > 0:
        print("   ✓ Password updated successfully!")
    else:
        print("   Creating new admin user...")
        cursor.execute(
            "INSERT INTO users (username, email, password_hash, grade, is_admin) VALUES (%s, %s, %s, %s, %s)",
            ('admin', 'admin@smartstudyhub.com', new_password_hash, 10, 1)
        )
        conn.commit()
        print("   ✓ Admin user created successfully!")

    conn.close()

    print("\n3. Testing login...")
    print("   Email: admin@smartstudyhub.com")
    print("   Password: admin123")
    print("   Try logging in now!")

except Exception as e:
    print(f"✗ Error: {e}")

print()
print("=" * 60)
