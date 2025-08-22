from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from uuid import UUID
import datetime

# Base User Schema
class UserBase(BaseModel):
    email: EmailStr
    name: Optional[str] = None

# Schema for creating a new user (e.g., registration)
class UserCreate(UserBase):
    password: str

# Schema for reading user data (e.g., from API responses)
class User(UserBase):
    id: UUID
    role: str
    login_method: str
    created_at: datetime.datetime

    class Config:
        orm_mode = True

# Schema for token data
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None
