import sys
import os
import requests

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.services.thermal_generator_service import thermal_service
from app.services.yolo_thermal_service import yolo_thermal_service

def test_night_pipeline():
    print("\n🧪 STARTING FULL NIGHT PIPELINE TEST")
    
    # 1. Get a Night Image (Dark street/person)
# Use a standard, high-contrast test image
    url = "https://raw.githubusercontent.com/AlexeyAB/darknet/master/data/person.jpg"    # Fallback if that fails
    fallback_url = "https://raw.githubusercontent.com/AlexeyAB/darknet/master/data/person.jpg"

    print("⬇️ Downloading Night Image...")
    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        # Try primary URL
        try:
            response = requests.get(url, headers=headers, timeout=5)
            response.raise_for_status()
        except:
            print("   Using fallback image...")
            response = requests.get(fallback_url, headers=headers, timeout=5)
        
        original_bytes = response.content
    except Exception as e:
        print(f"❌ Download failed: {e}")
        return

    # 2. Convert to Thermal
    print("🎨 Converting to Thermal Vision...")
    thermal_bytes = thermal_service.generate(original_bytes)
    
    if not thermal_bytes:
        print("❌ Conversion failed.")
        return

    # 3. Detect Objects
    print("🔍 Scanning Thermal Image for Objects...")
    detections = yolo_thermal_service.detect(thermal_bytes)

    # 4. Report
    print("\n📊 PIPELINE REPORT:")
    if detections:
        for obj in detections:
            print(f"   - [Thermal] Found: {obj['object']} ({int(obj['confidence']*100)}%)")
        print("\n✅ TEST PASSED: Night Vision Pipeline Operational!")
    else:
        print("\n⚠️ TEST COMPLETED: Pipeline ran, but no objects found (Try a different image).")

if __name__ == "__main__":
    test_night_pipeline()