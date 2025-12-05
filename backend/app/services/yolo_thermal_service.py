from ultralytics import YOLO
import io
from PIL import Image
import torch

class YoloThermalService:
    def __init__(self):
        print("🔄 Loading YOLO Thermal Model...")
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        
        # 💡 PRO TIP: In the future, train a custom model on thermal data 
        # and replace 'yolov8n.pt' with your path, e.g., 'models/thermal_v1.pt'
        # For now, standard YOLOv8n works surprisingly well on high-contrast thermal images.
        self.model_path = 'yolov8n.pt' 
        
        try:
            self.model = YOLO(self.model_path)
            print(f"✅ YOLO Thermal Model Loaded on {self.device.upper()}")
        except Exception as e:
            print(f"❌ Failed to load Thermal YOLO: {e}")
            raise e

    def detect(self, image_bytes: bytes):
        """
        Detects objects in a thermal (heatmap) image.
        """
        try:
            image = Image.open(io.BytesIO(image_bytes))
            
            # Lower confidence threshold slightly for thermal images
            # because features are less distinct than in daylight.
            results = self.model.predict(image, device=self.device, conf=0.4)
            
            detections = []
            for result in results:
                for box in result.boxes:
                    cls_id = int(box.cls[0])
                    class_name = self.model.names[cls_id]
                    confidence = float(box.conf[0])
                    bbox = box.xyxy[0].tolist()
                    
                    # We add a tag to identify these came from the thermal pipeline
                    detections.append({
                        "object": class_name,
                        "confidence": round(confidence, 2),
                        "bbox": [round(x, 2) for x in bbox],
                        "mode": "thermal"
                    })
            
            print(f"🔥 Thermal Scan Found: {len(detections)} objects")
            return detections

        except Exception as e:
            print(f"❌ Thermal Detection Error: {e}")
            return []

# Singleton
yolo_thermal_service = YoloThermalService()