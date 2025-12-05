from fastapi import APIRouter, HTTPException, Depends
from app.database.mongodb import db
from app.database.models.user import UserAuth, UserInDB
from app.utils.auth_utils import get_password_hash, verify_password, create_access_token

router = APIRouter()

@router.post("/signup")
async def signup(user: UserAuth):
    if db.db is None:
        raise HTTPException(status_code=503, detail="Database not connected")

    # Check if user exists
    existing_user = await db.db["users"].find_one({"username": user.username})
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already registered")

    # Hash password and save
    hashed_pw = get_password_hash(user.password)
    user_db = UserInDB(username=user.username, hashed_password=hashed_pw)
    
    await db.db["users"].insert_one(user_db.dict())
    return {"message": "User created successfully"}

@router.post("/login")
async def login(user: UserAuth):
    if db.db is None:
        raise HTTPException(status_code=503, detail="Database not connected")

    # Find user
    user_record = await db.db["users"].find_one({"username": user.username})
    if not user_record:
        raise HTTPException(status_code=400, detail="Invalid username or password")

    # Verify password
    if not verify_password(user.password, user_record["hashed_password"]):
        raise HTTPException(status_code=400, detail="Invalid username or password")

    # Generate Token
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}