from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.config import settings
from app.database.mongodb import db
from app.routers import auth
from app.routers import detect
from app.routers import logs

# CREATE APP FIRST
app = FastAPI(title=settings.PROJECT_NAME)

# MOUNT STATIC FILES
app.mount("/static", StaticFiles(directory="static"), name="static")

# ADD MIDDLEWARE
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# DATABASE EVENTS
@app.on_event("startup")
async def startup_db_client():
    db.connect()

@app.on_event("shutdown")
async def shutdown_db_client():
    db.close()

# ROOT ENDPOINT
@app.get("/")
def read_root():
    return {"message": "Smart Vision System API is Online"}

# REGISTER ROUTERS (after app is created)
app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(detect.router, prefix="/api/v1/detect", tags=["detection"])
app.include_router(logs.router, prefix="/api/v1/logs", tags=["logs"])