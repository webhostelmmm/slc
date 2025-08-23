from sqlalchemy import Column, String, Text, TIMESTAMP, func
from sqlalchemy.dialects.postgresql import UUID
import uuid
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(Text)
    email = Column(String, unique=True, nullable=False, index=True)
    hashed_password = Column(String, nullable=True) # Hashed password for email login
    login_method = Column(String, nullable=False) # 'email' or 'google'
    role = Column(String, nullable=False, default='user') # 'user', 'executive', 'main_admin'
    oauth_id = Column(String, unique=True, nullable=True) # Google's user ID
    created_at = Column(TIMESTAMP, server_default=func.now())

    # Add other fields from the spec as needed
    # profile_image: Mapped[Optional[str]]
    # department: Mapped[Optional[str]]
    # year: Mapped[Optional[str]]
    # phone: Mapped[Optional[str]]
    # registration_number: Mapped[Optional[str]]
    # registered_events: Mapped[List["Event"]] = relationship(secondary=event_registrations, back_populates="registrants")
    # bookmarked_resources: Mapped[List["Resource"]] = relationship(secondary=resource_bookmarks, back_populates="bookmarked_by")
    # activity_score: Mapped[int] = mapped_column(default=0)
    # achievements: Mapped[List[str]] = mapped_column(JSON, default=[])
