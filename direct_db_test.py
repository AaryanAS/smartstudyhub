"""
Direct Database Login Test
Bypasses Flask entirely to test database directly
"""
import mysql.connector
from db_config import MYSQL_CONFIG
from werkzeug.security import check_password_hash

print("=" * 70)
print("DIRECT DATABASE LOGIN TEST")
print("=" * 70)
print()

try:
    print("1. Connecting to MySQL database...")
    conn = mysql.connector.connect(**MYSQL_CONFIG)
    cursor = conn.cursor()
    print("   ✓ Connected successfully")

    print("\n2. Looking for admin user...")
    email = "admin@smartstudyhub.com"
    cursor.execute(
        "SELECT id, username, password_hash, is_admin FROM users WHERE email = %s", (email,))
    user = cursor.fetchone()

    if user:
        print(f"   ✓ User found:")
        print(f"     ID: {user[0]}")
        print(f"     Username: {user[1]}")
        print(f"     Is Admin: {user[3]}")
        print(f"     Password Hash: {user[2][:50]}...")

        print("\n3. Testing password verification...")
        password = "admin123"
        is_valid = check_password_hash(user[2], password)
        print(f"   Password '{password}' is valid: {is_valid}")

        if is_valid:
            print("\n🎉 DATABASE LOGIN TEST PASSED!")
            print("   The database credentials are correct.")
            print("   The issue is definitely in the Flask application or browser.")
        else:
            print("\n❌ DATABASE LOGIN TEST FAILED!")
            print("   The password hash in the database is incorrect.")

    else:
        print(f"   ✗ No user found with email: {email}")
        print("   You may need to recreate the admin user.")

    conn.close()

except Exception as e:
    print(f"   ✗ Database connection failed: {e}")

print()
print("=" * 70)
print("TEST COMPLETE")
print("=" * 70)
