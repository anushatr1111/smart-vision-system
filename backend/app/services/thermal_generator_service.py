import cv2
import numpy as np
import io
from PIL import Image

class ThermalGeneratorService:
    def __init__(self):
        print("✅ Thermal Generator Service (Pseudo-IR) Initialized.")

    def generate(self, image_bytes: bytes) -> bytes:
        """
        Converts a standard RGB image into a Pseudo-Thermal (Heatmap) image.
        """
        try:
            # 1. Convert Bytes to NumPy Array (OpenCV format)
            nparr = np.frombuffer(image_bytes, np.uint8)
            img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            
            if img is None:
                raise ValueError("Could not decode image")

            # 2. Convert to Grayscale (Intensity Map)
            # Thermal cameras essentially measure intensity of heat (infrared light).
            # In visual light, brightness often correlates with "information" we want to highlight.
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

            # 3. Apply Thermal Colormap
            # COLORMAP_JET (Blue=Cold, Red=Hot) or COLORMAP_INFERNO are best for this.
            # We use JET as it's the classic "Predator" vision look.
            thermal_img = cv2.applyColorMap(gray, cv2.COLORMAP_JET)

            # Optional: Add a slight blur to simulate the lower resolution of thermal sensors
            thermal_img = cv2.GaussianBlur(thermal_img, (3, 3), 0)

            # 4. Convert back to Bytes
            is_success, buffer = cv2.imencode(".jpg", thermal_img)
            if not is_success:
                raise ValueError("Could not encode thermal image")
            
            return buffer.tobytes()

        except Exception as e:
            print(f"❌ Thermal Generation Error: {e}")
            return None

# Singleton
thermal_service = ThermalGeneratorService()