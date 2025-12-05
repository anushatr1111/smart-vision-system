import os
import shutil
from datetime import datetime
from app.database.mongodb import db
from fastapi import UploadFile

# Where to save images locally
UPLOAD_DIR = "static/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

class LoggingService:
    async def save_log(self, file: UploadFile, mode: str, objects: list, thermal_bytes: bytes = None):
        """
        1. Saves the image(s) to disk.
        2. Inserts a record into MongoDB.
        """
        try:
            # Generate a unique filename using timestamp
            timestamp_str = datetime.now().strftime("%Y%m%d_%H%M%S")
            base_filename = f"{timestamp_str}_{file.filename}"
            
            # 1. Save Original Image
            original_path = os.path.join(UPLOAD_DIR, f"day_{base_filename}")
            
            # Reset file cursor to start to read it again
            await file.seek(0)
            with open(original_path, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)
            
            thermal_path = None
            
            # 2. Save Thermal Image (if Night mode)
            if mode == "night" and thermal_bytes:
                thermal_path = os.path.join(UPLOAD_DIR, f"thermal_{base_filename}")
                with open(thermal_path, "wb") as f:
                    f.write(thermal_bytes)

            # 3. Create Database Record
            log_entry = {
                "filename": base_filename,
                "mode": mode,
                "timestamp": datetime.utcnow(),
                "objects_detected": objects,
                "original_image_path": original_path,
                "thermal_image_path": thermal_path
            }
            
            if db.db is not None:
                new_log = await db.db["logs"].insert_one(log_entry)
                print(f"💾 Log saved to DB with ID: {new_log.inserted_id}")
                return str(new_log.inserted_id)
            else:
                print("⚠️ DB not connected. Log saved to disk only.")
                return "db_error"

        except Exception as e:
            print(f"❌ Logging Error: {e}")
            return None

logging_service = LoggingService()