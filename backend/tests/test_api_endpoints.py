import requests
import os

# Configuration
API_URL = "http://127.0.0.1:8000/api/v1/detect/"
TEST_IMAGE_PATH = "test_image.jpg"

def download_test_image():
    """Downloads a sample image if it doesn't exist."""
    if not os.path.exists(TEST_IMAGE_PATH):
        print("⬇️ Downloading test image...")
        # A nice street scene that works for generic testing
        url = "https://images.unsplash.com/photo-1542259681-d4cd7093db29?q=80&w=1000&auto=format&fit=crop"
        
        try:
            r = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
            with open(TEST_IMAGE_PATH, 'wb') as f:
                f.write(r.content)
            print("✅ Image downloaded.")
        except Exception as e:
            print(f"❌ Failed to download image: {e}")
            return False
    return True

def test_api():
    print(f"\n🚀 TESTING API at: {API_URL}")
    
    if not download_test_image():
        return

    # Prepare the file for upload
    files = {'file': open(TEST_IMAGE_PATH, 'rb')}
    
    try:
        # Send POST request
        print("📨 Sending request...")
        response = requests.post(API_URL, files=files)
        
        # Check Status
        if response.status_code == 200:
            data = response.json()
            print("\n✅ API SUCCESS!")
            print("------------------------------------------------")
            print(f"🎯 Mode:      {data['mode'].upper()}")
            print(f"📂 File:      {data['original_filename']}")
            print(f"🦅 Objects:   {len(data['objects'])}")
            
            # Print first few objects
            for obj in data['objects']:
                print(f"   - {obj['object']} ({obj['confidence']})")
                
            if data['processed_image_base64']:
                print(f"🌡️ Thermal Image: Received {len(data['processed_image_base64'])} bytes of Base64 data")
            else:
                print("☀️ Standard Image (No thermal conversion needed)")
            print("------------------------------------------------")
        else:
            print(f"❌ API FAILED: {response.status_code}")
            print(response.text)
            
    except Exception as e:
        print(f"❌ Connection Error: {e}")
        print("Make sure the server is running (uvicorn app.main:app)!")

    finally:
        files['file'].close()
        # Optional: cleanup
        # os.remove(TEST_IMAGE_PATH)

if __name__ == "__main__":
    test_api()