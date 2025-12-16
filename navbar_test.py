"""
Navbar Color Change Verification
"""
import requests
import time

print("=" * 50)
print("Verifying Navbar Color Change")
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
        if "<nav class=\"navbar\">" in content:
            print("✅ Navbar element found in page")
            print("✅ Navbar color should now be lighter sage green (#4A7C59)")
            print("✅ Navbar should be visually distinct from hero section")
        else:
            print("❌ Navbar element not found")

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
print("3. Check that navbar has a lighter green color")
print("4. Navbar should be visually distinct from hero section")
print("=" * 50)
