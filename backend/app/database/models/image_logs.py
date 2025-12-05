from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional

class DetectedObject(BaseModel):
    object: str
    confidence: float
    bbox: List[float]

class ImageLog(BaseModel):
    id: Optional[str] = Field(None, alias="_id") # MongoDB ID
    filename: str
    mode: str  # "day" or "night"
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    objects_detected: List[DetectedObject]
    
    # In a real app, these would be Cloud URLs (S3/Firebase).
    # For now, they will be local file paths.
    original_image_path: str
    thermal_image_path: Optional[str] = None 
    
    class Config:
        populate_by_name = True
        json_schema_extra = {
            "example": {
                "filename": "capture_01.jpg",
                "mode": "night",
                "objects_detected": [{"object": "person", "confidence": 0.92, "bbox": [0,0,100,100]}],
                "original_image_path": "/uploads/capture_01.jpg"
            }
        }