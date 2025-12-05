from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
import base64

# Import AI Services
from app.services.classifier_service import classifier
from app.services.yolo_day_service import yolo_day_service
from app.services.thermal_generator_service import thermal_service
from app.services.yolo_thermal_service import yolo_thermal_service

# Import Logging Service (Database)
from app.services.logging_service import logging_service

router = APIRouter()

@router.post("/")
async def detect_objects(file: UploadFile = File(...)):
    """
    Main Endpoint: 
    1. Receives an image.
    2. Classifies scene (Day vs Night).
    3. Runs appropriate AI pipeline (YOLO Day or Thermal+YOLO Night).
    4. Saves the results to MongoDB and local disk.
    5. Returns JSON to the Mobile App.
    """
    print(f"📨 Received request: {file.filename}")
    
    try:
        # 1. Read Image Bytes
        # We need to read it once for processing
        image_bytes = await file.read()
        
        # 2. Classify: Day vs Night
        scene_type = classifier.predict(image_bytes)
        print(f"🧠 Decision: Scene is {scene_type.upper()}")

        response_data = {
            "mode": scene_type,
            "original_filename": file.filename,
            "objects": [],
            "processed_image_base64": None, # Only used for thermal mode
            "message": ""
        }

        # Variable to hold thermal bytes if generated (for saving to disk later)
        thermal_bytes_for_save = None

        # 3. Execution Pipeline
        if scene_type == "day":
            # --- DAY MODE ---
            detections = yolo_day_service.detect(image_bytes)
            response_data["objects"] = detections
            response_data["message"] = "Standard Day Vision Active"

        else:
            # --- NIGHT MODE ---
            # A. Generate Thermal Image
            thermal_bytes = thermal_service.generate(image_bytes)
            thermal_bytes_for_save = thermal_bytes 
            
            if thermal_bytes:
                # B. Detect on Thermal Image
                detections = yolo_thermal_service.detect(thermal_bytes)
                
                # C. Prepare Base64 string so the App can display the thermal view immediately
                b64_img = base64.b64encode(thermal_bytes).decode('utf-8')
                
                response_data["objects"] = detections
                response_data["processed_image_base64"] = b64_img
                response_data["message"] = "Night Vision + Thermal Analysis Active"
            else:
                response_data["message"] = "Error generating thermal image"
                print("❌ Failed to generate thermal image")

        # 4. Save to Database & Disk
        # We await this to ensure data is safe before responding
        log_id = await logging_service.save_log(
            file, 
            scene_type, 
            response_data["objects"], 
            thermal_bytes_for_save
        )
        
        if log_id:
            response_data["log_id"] = log_id

        # 5. Return Results
        return JSONResponse(content=response_data)

    except Exception as e:
        print(f"❌ API Error: {str(e)}")
        # Print full traceback in console for easier debugging
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))