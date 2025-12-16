"""
Browser Simulation Test
"""
import requests
import json

print("=" * 60)
print("Browser Simulation Test")
print("=" * 60)
print()

# Test with exact same headers as browser
headers = {
    "Content-Type": "application/json",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Accept": "application/json, text/plain, */*",
    "Accept-Encoding": "gzip, deflate, br",
    "Accept-Language": "en-US,en;q=0.9",
    "Origin": "http://localhost:8080",
    "Referer": "http://localhost:8080/login"
}

login_data = {
    "email": "admin@smartstudyhub.com",
    "password": "admin123"
}

print("Sending login request with browser-like headers...")
try:
    response = requests.post(
        "http://localhost:8080/login",
        headers=headers,
        json=login_data,  # Using json= instead of data=json.dumps()
        timeout=10
    )

    print(f"Status Code: {response.status_code}")
    print(f"Response Headers: {dict(response.headers)}")

    try:
        response_data = response.json()
        print(f"Response JSON: {json.dumps(response_data, indent=2)}")
    except:
        print(f"Response Text: {response.text[:500]}")

    if response.status_code == 200:
        print("\n✅ LOGIN SUCCESSFUL!")
    else:
        print(f"\n❌ LOGIN FAILED with status {response.status_code}")

except Exception as e:
    print(f"❌ ERROR: {e}")

print()
print("=" * 60)
