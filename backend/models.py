from sqlalchemy import (Column, String, Text, TIMESTAMP, func, ForeignKey, Table,
                        Integer, Float, Boolean, JSON,DateTime)
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
from .database import Base

# Association Table for User-Event registrations
event_registrations = Table('event_registrations', Base.metadata,
    Column('user_id', UUID(as_uuid=True), ForeignKey('users.id'), primary_key=True),
    Column('event_id', UUID(as_uuid=True), ForeignKey('events.id'), primary_key=True)
)

# Association Table for User-Resource bookmarks
resource_bookmarks = Table('resource_bookmarks', Base.metadata,
    Column('user_id', UUID(as_uuid=True), ForeignKey('users.id'), primary_key=True),
    Column('resource_id', UUID(as_uuid=True), ForeignKey('resources.id'), primary_key=True)
)

class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(Text)
    email = Column(String, unique=True, nullable=False, index=True)
    hashed_password = Column(String, nullable=True)
    login_method = Column(String, nullable=False) # 'email' or 'google'
    role = Column(String, nullable=False, default='user') # 'user', 'executive', 'main_admin'
    oauth_id = Column(String, unique=True, nullable=True)
    created_at = Column(TIMESTAMP, server_default=func.now())
    profile_image = Column(String)
    department = Column(String)
    year = Column(String)
    phone = Column(String)
    registration_number = Column(String)
    activity_score = Column(Integer, default=0)
    achievements = Column(JSON, default=[])

    registered_events = relationship("Event", secondary=event_registrations, back_populates="registrants")
    bookmarked_resources = relationship("Resource", secondary=resource_bookmarks, back_populates="bookmarked_by")

class Event(Base):
    __tablename__ = "events"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String, nullable=False)
    description = Column(Text)
    detailed_description = Column(Text)
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime, nullable=False)
    location = Column(String)
    capacity = Column(Integer)
    category = Column(String)
    image = Column(String)
    registration_open = Column(Boolean, default=True)
    registration_deadline = Column(DateTime)
    organizer = Column(String)
    tags = Column(JSON, default=[])
    registration_fee = Column(Integer, default=0)
    certificates = Column(Boolean, default=False)
    speakers = Column(JSON, default=[])

    registrants = relationship("User", secondary=event_registrations, back_populates="registered_events")

class Resource(Base):
    __tablename__ = "resources"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String, nullable=False)
    description = Column(Text)
    category = Column(String)
    subcategory = Column(String)
    file_type = Column(String)
    file_size = Column(String)
    downloads = Column(Integer, default=0)
    rating = Column(Float, default=0.0)
    upload_date = Column(DateTime, server_default=func.now())
    tags = Column(JSON, default=[])
    version = Column(String)
    uploader = Column(String)

    bookmarked_by = relationship("User", secondary=resource_bookmarks, back_populates="bookmarked_resources")

class LibraryBook(Base):
    __tablename__ = "library_books"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String, nullable=False)
    author = Column(String)
    isbn = Column(String, unique=True)
    category = Column(String)
    availability = Column(String, default="Available")
    location = Column(String)
    image = Column(String)
    copies_total = Column(Integer, default=1)
    copies_available = Column(Integer, default=1)
    rating = Column(Float, default=0.0)
    description = Column(Text)
    due_date = Column(DateTime, nullable=True)

class Announcement(Base):
    __tablename__ = "announcements"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String, nullable=False)
    content = Column(Text)
    date = Column(DateTime, server_default=func.now())
    priority = Column(String, default="medium")
    author = Column(String)
    category = Column(String)
    image = Column(String)

class Form(Base):
    __tablename__ = "forms"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String, nullable=False)
    description = Column(Text)
    category = Column(String)
    status = Column(String, default="active")
    submissions = Column(Integer, default=0)
    fields = Column(JSON, default=[])
