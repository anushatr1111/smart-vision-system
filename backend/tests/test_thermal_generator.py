import sys
import os
import requests

# Add backend to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.services.thermal_generator_service import thermal_service

def test_generation():
    print("\n🧪 STARTING THERMAL GENERATION TEST")
    
    # Use a dark image to test the "night" aspect
    url = "https://images.unsplash.com/photo-1472552944129-b035e9ea63cc?q=80&w=1000&auto=format&fit=crop"
    # Fallback to the reliable "dog" image if unsplash blocks us
    url = "https://raw.githubusercontent.com/AlexeyAB/darknet/master/data/dog.jpg"

    print("⬇️ Downloading Source Image...")
    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        original_bytes = response.content
    except Exception as e:
        print(f"❌ Download failed: {e}")
        return

    print("🎨 Generating Thermal Version...")
    thermal_bytes = thermal_service.generate(original_bytes)

    if thermal_bytes:
        # Save it to disk so you can see it
        output_path = "test_thermal_output.jpg"
        with open(output_path, "wb") as f:
            f.write(thermal_bytes)
        
        print(f"✅ SUCCESS! Thermal image saved to: {os.path.abspath(output_path)}")
        print("👉 Go open that file and check if it looks like predator vision!")
    else:
        print("❌ Generation failed.")

if __name__ == "__main__":
    test_generation()