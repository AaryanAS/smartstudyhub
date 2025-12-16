"""
Manual Flask Route Test
Tests the login route directly without browser
"""
from werkzeug.security import check_password_hash
from app import app, get_db
import sys
import os
sys.path.append(os.getcwd())


print("=" * 70)
print("MANUAL FLASK ROUTE TEST")
print("=" * 70)
print()

# Create a test client
with app.test_client() as client:
    print("1. Testing GET /login route...")
    response = client.get('/login')
    print(f"   Status Code: {response.status_code}")
    print(f"   Content Type: {response.content_type}")

    if response.status_code == 200:
        print("   ✓ Login page loads correctly")
        content = response.get_data(as_text=True)
        if "password" in content.lower() and "toggle" in content.lower():
            print("   ✓ Password toggle elements found")
        else:
            print("   ⚠️  Password toggle elements missing")
    else:
        print("   ✗ Login page failed to load")

    print("\n2. Testing POST /login route...")

    # Test with correct credentials
    login_data = {
        'email': 'admin@smartstudyhub.com',
        'password': 'admin123'
    }

    response = client.post('/login',
                           json=login_data,
                           content_type='application/json')

    print(f"   Status Code: {response.status_code}")
    print(f"   Content Type: {response.content_type}")
    print(f"   Response Data: {response.get_data(as_text=True)}")

    if response.status_code == 200:
        print("   ✓ Login route works correctly")
    elif response.status_code == 401:
        print("   ✗ Invalid credentials returned")

        # Let's debug what the app is seeing
        print("\n3. Debugging database query...")

        # Manually check what the app sees
        with app.app_context():
            conn = get_db()
            cursor = conn.cursor()

            # Import the fetch_one function
            from app import fetch_one

            user = fetch_one(
                cursor, 'SELECT * FROM users WHERE email = ?', (login_data['email'],))

            if user:
                print(f"   ✓ User found in database:")
                print(f"     ID: {user['id']}")
                print(f"     Username: {user['username']}")
                print(f"     Is Admin: {user['is_admin']}")

                password_valid = check_password_hash(
                    user['password_hash'], login_data['password'])
                print(f"     Password Valid: {password_valid}")

                if not password_valid:
                    print("   ⚠️  PASSWORD HASH MISMATCH!")
                    print(f"     Stored Hash: {user['password_hash'][:60]}...")
                    print(
                        f"     Computed Hash: {check_password_hash.__name__}")
            else:
                print("   ✗ User not found in database")

            conn.close()

    else:
        print(f"   ✗ Unexpected status code: {response.status_code}")

print()
print("=" * 70)
print("FLASK ROUTE TEST COMPLETE")
print("=" * 70)
