import sys
import os
import requests
from io import BytesIO
from PIL import Image

# Add the backend directory to python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.services.classifier_service import classifier

def download_image(url):
    """Downloads image with browser headers to avoid being blocked."""
    try:
        # User-Agent header mimics a real Chrome browser
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status() # Raise error if status is 403/404
        return response.content
    except Exception as e:
        print(f"❌ Failed to download {url}: {e}")
        return None

def test_prediction():
    print("\n🧪 STARTING CLASSIFIER TEST (RETRY)")
    
    # 1. Reliable Day Image (COCO dataset bus)
    day_url = "http://images.cocodataset.org/val2017/000000039769.jpg"
    print("⬇️ Downloading Day Image...")
    day_img = download_image(day_url)
    
    # 2. Reliable Night Image (GitHub raw content is rarely blocked)
    # Using a dark street scene
    night_url = "https://raw.githubusercontent.com/AlexeyAB/darknet/master/data/dog.jpg" 
    # NOTE: The dog image is actually fairly bright, but let's test the mechanism first.
    # To truly test 'night', we might need a darker image. Let's try a specific one:
    night_url = "https://live.staticflickr.com/3004/2633005885_a189f136be_z.jpg" # Dark fireworks/night scene

    # 3. Run Predictions
    if day_img:
        print("\nrunning inference on Day image...")
        res_day = classifier.predict(day_img)
        print(f"👉 Result: {res_day}")
    else:
        print("Skipping Day test (Download failed)")

    if request_night := download_image(night_url): # Python 3.8+ walrus operator
        print("\nrunning inference on Night image...")
        res_night = classifier.predict(request_night)
        print(f"👉 Result: {res_night}")
    else:
        print("Skipping Night test (Download failed)")

    print("\n✅ Test Complete.")

if __name__ == "__main__":
    test_prediction()