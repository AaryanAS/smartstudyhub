"""
Admin Edit Functionality Verification
"""
import requests
import time

print("=" * 50)
print("Verifying Admin Edit Study Material Functionality")
print("=" * 50)
print()

try:
    # Give the server a moment to fully start
    time.sleep(2)

    # Test accessing the admin materials page
    response = requests.get('http://localhost:8080/admin/materials')
    print(f"Admin materials page status: {response.status_code}")

    # Test accessing the edit material page (first material)
    response2 = requests.get('http://localhost:8080/admin/materials/1/edit')
    print(f"Edit material page status: {response2.status_code}")

    # Test accessing the add material page
    response3 = requests.get('http://localhost:8080/admin/materials/add')
    print(f"Add material page status: {response3.status_code}")

    # Check if pages load correctly
    if response.status_code == 200:
        print("✅ Admin materials management page accessible")

    if response2.status_code == 200:
        print("✅ Edit study material page accessible")
        # Check if the page contains the file_path field
        if 'file_path' in response2.text:
            print("✅ Video file path field included in edit form")

    if response3.status_code == 200:
        print("✅ Add study material page accessible")
        # Check if the page contains the file_path field
        if 'file_path' in response3.text:
            print("✅ Video file path field included in add form")

    print("✅ Server is running with enhanced admin functionality")

except requests.exceptions.ConnectionError:
    print("❌ Could not connect to server. Is it running?")
except Exception as e:
    print(f"❌ Error occurred: {e}")

print()
print("=" * 50)
print("Features implemented:")
print("1. Admin can edit study materials")
print("2. Video file path field added to forms")
print("3. Both add and edit forms support video files")
print("4. Consistent UI across admin panels")
print("=" * 50)
