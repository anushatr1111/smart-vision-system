from fastapi import APIRouter, HTTPException
from app.database.mongodb import db

router = APIRouter()

@router.get("/")
async def get_logs(limit: int = 50):
    """
    Fetch the latest detection logs from MongoDB.
    """
    if db.db is None:
        raise HTTPException(status_code=503, detail="Database not connected")
        
    # Fetch logs, sorted by newest first
    cursor = db.db["logs"].find().sort("timestamp", -1).limit(limit)
    logs = await cursor.to_list(length=limit)
    
    # 🔧 FIX: Convert ObjectId to string so JSON doesn't crash
    for log in logs:
        if "_id" in log:
            log["_id"] = str(log["_id"])
            
    return logs