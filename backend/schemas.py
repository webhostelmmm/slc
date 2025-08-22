from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List, Any
from uuid import UUID
import datetime

# --- Token Schemas ---
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

# --- User Schemas ---
class UserBase(BaseModel):
    email: EmailStr
    name: Optional[str] = None
    profile_image: Optional[str] = None
    department: Optional[str] = None
    year: Optional[str] = None
    phone: Optional[str] = None
    registration_number: Optional[str] = None

class UserCreate(UserBase):
    password: str

class UserUpdate(UserBase):
    pass

class User(UserBase):
    id: UUID
    role: str
    login_method: str
    created_at: datetime.datetime
    activity_score: int
    achievements: List[str] = []

    class Config:
        orm_mode = True

# --- Event Schemas ---
class EventBase(BaseModel):
    title: str
    description: Optional[str] = None
    detailed_description: Optional[str] = None
    start_time: datetime.datetime
    end_time: datetime.datetime
    location: Optional[str] = None
    capacity: Optional[int] = None
    category: Optional[str] = None
    image: Optional[str] = None
    registration_open: bool = True
    registration_deadline: Optional[datetime.datetime] = None
    organizer: Optional[str] = None
    tags: List[str] = []
    registration_fee: int = 0
    certificates: bool = False
    speakers: List[Any] = []

class EventCreate(EventBase):
    pass

class EventUpdate(EventBase):
    pass

class Event(EventBase):
    id: UUID
    registrants: List[User] = []

    class Config:
        orm_mode = True

# --- Resource Schemas ---
class ResourceBase(BaseModel):
    title: str
    description: Optional[str] = None
    category: Optional[str] = None
    subcategory: Optional[str] = None
    file_type: Optional[str] = None
    file_size: Optional[str] = None
    tags: List[str] = []
    version: Optional[str] = None
    uploader: Optional[str] = None

class ResourceCreate(ResourceBase):
    pass

class ResourceUpdate(ResourceBase):
    pass

class Resource(ResourceBase):
    id: UUID
    downloads: int
    rating: float
    upload_date: datetime.datetime
    bookmarked_by: List[User] = []

    class Config:
        orm_mode = True

# --- Library Book Schemas ---
class LibraryBookBase(BaseModel):
    title: str
    author: Optional[str] = None
    isbn: Optional[str] = None
    category: Optional[str] = None
    availability: str = "Available"
    location: Optional[str] = None
    image: Optional[str] = None
    copies_total: int = 1
    copies_available: int = 1
    description: Optional[str] = None
    due_date: Optional[datetime.datetime] = None

class LibraryBookCreate(LibraryBookBase):
    pass

class LibraryBookUpdate(LibraryBookBase):
    pass

class LibraryBook(LibraryBookBase):
    id: UUID
    rating: float

    class Config:
        orm_mode = True

# --- Announcement Schemas ---
class AnnouncementBase(BaseModel):
    title: str
    content: Optional[str] = None
    priority: str = "medium"
    author: Optional[str] = None
    category: Optional[str] = None
    image: Optional[str] = None

class AnnouncementCreate(AnnouncementBase):
    pass

class AnnouncementUpdate(AnnouncementBase):
    pass

class Announcement(AnnouncementBase):
    id: UUID
    date: datetime.datetime

    class Config:
        orm_mode = True

# --- Form Schemas ---
class FormBase(BaseModel):
    title: str
    description: Optional[str] = None
    category: Optional[str] = None
    status: str = "active"
    fields: List[Any] = []

class FormCreate(FormBase):
    pass

class FormUpdate(FormBase):
    pass

class Form(FormBase):
    id: UUID
    submissions: int

    class Config:
        orm_mode = True
