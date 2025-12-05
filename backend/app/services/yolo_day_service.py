from ultralytics import YOLO
import io
from PIL import Image
import torch
import numpy as np

class YoloDayService:
    def __init__(self):
        print("🔄 Loading YOLOv8 Day Model...")
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        
        # This automatically downloads 'yolov8n.pt' from Ultralytics if not found locally
        try:
            self.model = YOLO('yolov8n.pt') 
            print(f"✅ YOLOv8 Day Model Loaded on {self.device.upper()}")
        except Exception as e:
            print(f"❌ Failed to load YOLO model: {e}")
            raise e

    def detect(self, image_bytes: bytes):
        """
        Runs object detection on the provided image bytes.
        Returns a list of detected objects.
        """
        try:
            # Convert bytes to PIL Image
            image = Image.open(io.BytesIO(image_bytes))
            
            # Run Inference
            results = self.model.predict(image, device=self.device, conf=0.5) 
            # conf=0.5 means we only keep objects with >50% confidence
            
            detections = []
            
            # YOLO returns a list of result objects (one per image)
            for result in results:
                # result.boxes contains the detection data
                for box in result.boxes:
                    # Get Class ID and Name
                    cls_id = int(box.cls[0])
                    class_name = self.model.names[cls_id]
                    
                    # Get Confidence
                    confidence = float(box.conf[0])
                    
                    # Get Bounding Box Coordinates (x1, y1, x2, y2)
                    bbox = box.xyxy[0].tolist() 
                    
                    detections.append({
                        "object": class_name,
                        "confidence": round(confidence, 2),
                        "bbox": [round(x, 2) for x in bbox]
                    })
            
            print(f"🦅 Detected {len(detections)} objects: {[d['object'] for d in detections]}")
            return detections

        except Exception as e:
            print(f"❌ YOLO Detection Error: {e}")
            return []

# Singleton instance
yolo_day_service = YoloDayService()