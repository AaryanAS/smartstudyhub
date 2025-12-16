"""
Comprehensive Login Diagnostic
"""
import mysql.connector
from db_config import MYSQL_CONFIG
from werkzeug.security import check_password_hash, generate_password_hash
import json
import requests

print("=" * 70)
print("COMPREHENSIVE LOGIN DIAGNOSTIC")
print("=" * 70)
print()

# Test 1: Database Connection
print("🔍 TEST 1: Database Connection")
try:
    conn = mysql.connector.connect(**MYSQL_CONFIG)
    cursor = conn.cursor()
    cursor.execute("SELECT DATABASE()")
    db = cursor.fetchone()
    print(f"   ✓ Connected to database: {db[0]}")

    # Check admin user
    cursor.execute("SELECT id, username, email, password_hash, is_admin FROM users WHERE email = %s",
                   ("admin@smartstudyhub.com",))
    user = cursor.fetchone()

    if user:
        print(f"   ✓ Admin user found:")
        print(f"     ID: {user[0]}")
        print(f"     Username: {user[1]}")
        print(f"     Email: {user[2]}")
        print(f"     Is Admin: {user[4]}")
        print(f"     Password Hash Length: {len(user[3])}")
    else:
        print("   ✗ Admin user NOT found!")

    conn.close()
except Exception as e:
    print(f"   ✗ Database connection failed: {e}")

print()

# Test 2: Password Hash Analysis
print("🔍 TEST 2: Password Hash Analysis")
try:
    conn = mysql.connector.connect(**MYSQL_CONFIG)
    cursor = conn.cursor()
    cursor.execute("SELECT password_hash FROM users WHERE email = %s",
                   ("admin@smartstudyhub.com",))
    result = cursor.fetchone()

    if result:
        password_hash = result[0]
        print(f"   Hash Algorithm: {password_hash.split('$')[0]}")
        print(f"   Hash Preview: {password_hash[:60]}...")

        # Test password verification
        print("\n   Testing password verification:")
        correct_password = check_password_hash(password_hash, "admin123")
        wrong_password = check_password_hash(password_hash, "wrongpassword")

        print(f"     'admin123' is correct: {correct_password}")
        print(f"     'wrongpassword' is correct: {wrong_password}")

        if not correct_password:
            print("   ⚠️  PASSWORD HASH ISSUE DETECTED!")
            print("   Regenerating password hash...")

            # Regenerate password
            new_hash = generate_password_hash("admin123")
            cursor.execute("UPDATE users SET password_hash = %s WHERE email = %s",
                           (new_hash, "admin@smartstudyhub.com"))
            conn.commit()

            print(f"   New hash: {new_hash[:60]}...")

            # Test again
            new_correct = check_password_hash(new_hash, "admin123")
            print(f"   New hash verification: {new_correct}")

    else:
        print("   ✗ No admin user found to analyze")

    conn.close()
except Exception as e:
    print(f"   ✗ Password analysis failed: {e}")

print()

# Test 3: API Login Test
print("🔍 TEST 3: API Login Test")
try:
    login_data = {
        "email": "admin@smartstudyhub.com",
        "password": "admin123"
    }

    print("   Sending login request...")
    response = requests.post(
        "http://localhost:8080/login",
        headers={"Content-Type": "application/json"},
        data=json.dumps(login_data),
        timeout=10
    )

    print(f"   Status Code: {response.status_code}")
    print(f"   Response Headers: {dict(response.headers)}")

    try:
        response_data = response.json()
        print(f"   Response JSON: {json.dumps(response_data, indent=2)}")
    except:
        print(f"   Response Text: {response.text[:200]}...")

    if response.status_code == 200:
        print("   ✓ LOGIN SUCCESSFUL VIA API!")
    elif response.status_code == 401:
        print("   ✗ LOGIN FAILED - Invalid credentials")
    else:
        print(f"   ✗ LOGIN FAILED - HTTP {response.status_code}")

except requests.exceptions.ConnectionError:
    print("   ✗ CONNECTION ERROR - Server not running")
except requests.exceptions.Timeout:
    print("   ✗ TIMEOUT - Server not responding")
except Exception as e:
    print(f"   ✗ API test failed: {e}")

print()

# Test 4: Check App Routes
print("🔍 TEST 4: Checking App Routes")
try:
    response = requests.get("http://localhost:8080/", timeout=5)
    print(f"   Homepage Status: {response.status_code}")

    response = requests.get("http://localhost:8080/login", timeout=5)
    print(f"   Login Page Status: {response.status_code}")

    if response.status_code == 200:
        content = response.text
        if "password" in content.lower() and "eye" in content.lower():
            print("   ✓ Password toggle HTML found in login page")
        else:
            print("   ⚠️  Password toggle HTML NOT found in login page")

except Exception as e:
    print(f"   ✗ Route check failed: {e}")

print()
print("=" * 70)
print("DIAGNOSTIC COMPLETE")
print("=" * 70)
