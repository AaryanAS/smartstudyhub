"""
Comprehensive Application Test
"""
import requests

print("=" * 60)
print("Comprehensive Application Test")
print("=" * 60)
print()

# Create a session to maintain cookies
session = requests.Session()

# First login
print("1. Logging in as admin...")
login_response = session.post(
    'http://localhost:8080/login',
    json={
        'email': 'admin@smartstudyhub.com',
        'password': 'admin123'
    },
    headers={'Content-Type': 'application/json'}
)

if login_response.status_code == 200:
    print("   ✓ Login successful")

    # Test various pages
    test_pages = [
        ('Admin Dashboard', '/admin'),
        ('User Management', '/admin/users'),
        ('Study Materials', '/admin/materials'),
        ('Quizzes', '/admin/quizzes'),
        ('Discussions', '/admin/discussions'),
        ('Careers', '/admin/careers')
    ]

    all_passed = True

    for page_name, page_url in test_pages:
        print(f"\n2. Testing {page_name}...")
        response = session.get(f'http://localhost:8080{page_url}')

        print(f"   Status Code: {response.status_code}")
        if response.status_code == 200:
            print(f"   ✓ {page_name} accessible")
        else:
            print(f"   ✗ {page_name} failed")
            all_passed = False

    if all_passed:
        print("\n🎉 ALL TESTS PASSED!")
        print("✅ The application is working correctly")
    else:
        print("\n❌ Some tests failed")

else:
    print("   ✗ Login failed")

print()
print("=" * 60)
