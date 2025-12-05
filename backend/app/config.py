import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Smart Vision System"
    API_V1_STR: str = "/api/v1"
    
    # Database (Defaulting to Localhost for now)
    MONGO_URI: str = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    DB_NAME: str = os.getenv("DB_NAME", "smart_vision_db")

    # Security (Change these in production!)
    SECRET_KEY: str = os.getenv("SECRET_KEY", "super_secret_key_change_me")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Model Paths (Using Hugging Face cache by default, or local paths)
    HF_CLASSIFIER_MODEL: str = "jonathandinu/mobileNetV3-day-night-classification"
    HF_YOLO_DAY_MODEL: str = "ultralytics/yolov8n.pt" 
    HF_THERMAL_GAN_MODEL: str = "thermalgan/night-thermal-converter" # Placeholder name
    HF_YOLO_THERMAL_MODEL: str = "keremberke/yolov5m-flir-thermal"

    class Config:
        env_file = ".env"

settings = Settings()