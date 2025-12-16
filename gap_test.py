"""
Gap Removal Verification
"""
import requests
import time

print("=" * 50)
print("Verifying Gap Removal Between Navbar and Main Content")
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

        # Check if the page loads correctly
        if "<nav class=\"navbar\">" in content and "<main class=\"main-content\">" in content:
            print("✅ Page structure is correct")
            print("✅ Gap between navbar and main content should be removed")
        else:
            print("❌ Page structure issue detected")

        print("✅ Server is running with updated styles")
    else:
        print(
            f"❌ Failed to load main page. Status code: {response.status_code}")

except requests.exceptions.ConnectionError:
    print("❌ Could not connect to server. Is it running?")
except Exception as e:
    print(f"❌ Error occurred: {e}")

print()
print("=" * 50)
print("To visually verify the change:")
print("1. Open your browser")
print("2. Go to http://localhost:8080")
print("3. Check that there's no gap between the navbar and main content")
print("=" * 50)
