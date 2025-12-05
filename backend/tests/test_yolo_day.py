import sys
import os
import requests

# Add backend to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.services.yolo_day_service import yolo_day_service

def test_yolo():
    print("\n🧪 STARTING YOLO DETECTION TEST")
    
    # Use the image we know works (the cat/couch image)
    url = "http://images.cocodataset.org/val2017/000000039769.jpg"
    
    print("⬇️ Downloading Image...")
    # Basic header to avoid 403 blocks
    headers = {'User-Agent': 'Mozilla/5.0'}
    response = requests.get(url, headers=headers)
    
    if response.status_code == 200:
        print("📸 Running YOLOv8 Inference...")
        results = yolo_day_service.detect(response.content)
        
        print("\n📊 DETAILED RESULTS:")
        for obj in results:
            print(f"   - Found: {obj['object']} ({int(obj['confidence']*100)}%)")
        
        if len(results) > 0:
            print("\n✅ TEST PASSED: Objects detected!")
        else:
            print("\n⚠️ TEST COMPLETED: No objects found (Check confidence threshold).")
    else:
        print("❌ Failed to download test image.")

if __name__ == "__main__":
    test_yolo()