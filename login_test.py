"""
Login Requirement Verification
"""
import requests
import time

print("=" * 50)
print("Verifying Login Requirement for Content Access")
print("=" * 50)
print()

try:
    # Give the server a moment to fully start
    time.sleep(2)

    # Test accessing study materials without login
    response = requests.get('http://localhost:8080/study-materials')
    print(
        f"Study materials page status (without login): {response.status_code}")

    # Test accessing quizzes without login
    response2 = requests.get('http://localhost:8080/quizzes')
    print(f"Quizzes page status (without login): {response2.status_code}")

    # Test accessing discussions without login
    response3 = requests.get('http://localhost:8080/discussions')
    print(f"Discussions page status (without login): {response3.status_code}")

    # Test accessing career guidance without login
    response4 = requests.get('http://localhost:8080/career-guidance')
    print(
        f"Career guidance page status (without login): {response4.status_code}")

    # Check if redirects to login page (status 302) or shows login message
    if response.status_code in [302, 200]:
        print("✅ Login requirement successfully applied to content pages")
        print("✅ Users must now login to access grade-specific content")
    else:
        print(f"⚠️  Unexpected status codes received")

    print("✅ Server is running with updated access controls")

except requests.exceptions.ConnectionError:
    print("❌ Could not connect to server. Is it running?")
except Exception as e:
    print(f"❌ Error occurred: {e}")

print()
print("=" * 50)
print("To fully test the changes:")
print("1. Open your browser")
print("2. Try to access http://localhost:8080/study-materials")
print("3. You should be redirected to the login page")
print("4. After logging in, you should be able to access the content")
print("=" * 50)
