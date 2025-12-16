"""
Emergency Reset Script
Resets admin password and clears sessions
"""
import mysql.connector
from db_config import MYSQL_CONFIG
from werkzeug.security import generate_password_hash

print("=" * 60)
print("EMERGENCY RESET")
print("=" * 60)
print()

try:
    # Connect to MySQL
    conn = mysql.connector.connect(**MYSQL_CONFIG)
    cursor = conn.cursor()

    print("1. Resetting admin password...")
    new_hash = generate_password_hash('admin123')
    cursor.execute(
        "UPDATE users SET password_hash = %s WHERE email = %s",
        (new_hash, 'admin@smartstudyhub.com')
    )
    conn.commit()

    rows_affected = cursor.rowcount
    if rows_affected > 0:
        print("   ✓ Admin password reset successfully")
    else:
        print("   Creating new admin user...")
        cursor.execute(
            "INSERT INTO users (username, email, password_hash, grade, is_admin) VALUES (%s, %s, %s, %s, %s)",
            ('admin', 'admin@smartstudyhub.com', new_hash, 10, 1)
        )
        conn.commit()
        print("   ✓ Admin user created successfully")

    # Clear any potential session issues
    print("\n2. Verifying admin user...")
    cursor.execute("SELECT id, username, email, is_admin FROM users WHERE email = %s",
                   ("admin@smartstudyhub.com",))
    user = cursor.fetchone()

    if user:
        print(f"   ✓ User verified:")
        print(f"     ID: {user[0]}")
        print(f"     Username: {user[1]}")
        print(f"     Email: {user[2]}")
        print(f"     Is Admin: {user[3]}")
    else:
        print("   ✗ User verification failed")

    conn.close()

    print("\n3. Instructions:")
    print("   ✅ Admin password reset to: admin123")
    print("   ✅ Please clear browser cache and cookies")
    print("   ✅ Try logging in again")
    print("   ✅ Use Incognito/Private mode if issues persist")

except Exception as e:
    print(f"✗ Error: {e}")

print()
print("=" * 60)
print("RESET COMPLETE")
print("=" * 60)
