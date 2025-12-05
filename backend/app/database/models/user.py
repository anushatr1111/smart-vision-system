from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class UserAuth(BaseModel):
    username: str
    password: str

class UserInDB(BaseModel):
    username: str
    hashed_password: str