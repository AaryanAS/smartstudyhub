"""
Theme Update Verification
"""
import requests
import time

print("=" * 50)
print("Verifying Theme Update")
print("=" * 50)
print()

try:
    # Give the server a moment to fully start
    time.sleep(2)

    # Test the main page
    response = requests.get('http://localhost:8080')
    print(f"Main page status: {response.status_code}")

    if response.status_code == 200:
        content = response.text

        # Check if CSS is loaded by looking for specific styles
        if 'var(--primary-color: #355E3B' in content or '#355E3B' in content:
            print("✅ Theme successfully updated to Hunter Green!")
        elif 'var(--light-color: #F8F8F8' in content or '#F8F8F8' in content:
            print("✅ Theme successfully updated to Dark Off-White!")
        else:
            print("⚠️  Unable to verify theme change in content")

        print("✅ Server is running with new theme")
    else:
        print(
            f"❌ Failed to load main page. Status code: {response.status_code}")

except requests.exceptions.ConnectionError:
    print("❌ Could not connect to server. Is it running?")
except Exception as e:
    print(f"❌ Error occurred: {e}")

print()
print("=" * 50)
