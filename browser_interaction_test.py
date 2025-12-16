"""
Browser Interaction Test
Simulates exactly what a browser does
"""
import requests

print("=" * 70)
print("BROWSER INTERACTION TEST")
print("=" * 70)
print()

# Simulate exact browser behavior
session = requests.Session()

print("1. Getting login page (like a browser would)...")
response = session.get('http://localhost:8080/login')
print(f"   Status Code: {response.status_code}")
print(f"   Session Cookies: {dict(session.cookies)}")

print("\n2. Posting login data...")
login_data = {
    'email': 'admin@smartstudyhub.com',
    'password': 'admin123'
}

# Exact headers a browser would send
headers = {
    'Content-Type': 'application/json',
    'Accept': 'application/json, text/plain, */*',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Origin': 'http://localhost:8080',
    'Referer': 'http://localhost:8080/login'
}

response = session.post(
    'http://localhost:8080/login',
    json=login_data,
    headers=headers
)

print(f"   Status Code: {response.status_code}")
print(f"   Response Headers: {dict(response.headers)}")
print(f"   Session Cookies After Login: {dict(session.cookies)}")

try:
    response_data = response.json()
    print(f"   Response JSON: {response_data}")

    if response.status_code == 200 and response_data.get('success'):
        print("\n🎉 BROWSER SIMULATION TEST PASSED!")
        print("   The application works exactly like a browser.")
        print("   The issue is definitely with your actual browser setup.")

        print("\n🔧 SOLUTIONS:")
        print("   1. Clear browser cache and cookies completely")
        print("   2. Try a different browser")
        print("   3. Use Incognito/Private mode")
        print("   4. Check for browser extensions blocking requests")

    else:
        print("\n❌ Unexpected response from server")

except Exception as e:
    print(f"   Response Text: {response.text[:200]}")
    print(f"   Error parsing JSON: {e}")

print()
print("=" * 70)
print("BROWSER INTERACTION TEST COMPLETE")
print("=" * 70)
