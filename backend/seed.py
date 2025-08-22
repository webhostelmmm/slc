import json
from datetime import datetime
from uuid import uuid4
from sqlalchemy.orm import sessionmaker
from .database import engine, Base
from .models import User, Event, Resource, LibraryBook, Announcement, Form
from .auth import get_password_hash

# Sample data converted from JS to Python
sample_data = {
    "users": [
        {
            "id": "user1",
            "name": "Priya Sharma",
            "email": "priya.sharma@mmmut.ac.in",
            "role": "user",
            "login_method": "google",
            "created_at": "2024-08-15T10:30:00Z",
            "profile_image": "https://images.unsplash.com/photo-1494790108755-2616b612b786?w=150&h=150&fit=crop&crop=face",
            "department": "Computer Science Engineering",
            "year": "3rd Year",
            "phone": "+91 9876543210",
            "registration_number": "2022CSE045",
            "activity_score": 85,
            "achievements": ["Early Bird", "Resource Explorer", "Active Participant"],
            "registered_events": ["event1", "event2"],
            "bookmarked_resources": ["resource1", "resource2"]
        },
        {
            "id": "admin1",
            "name": "Dr. Rajesh Kumar",
            "email": "rajesh.kumar@mmmut.ac.in",
            "role": "main_admin",
            "login_method": "email",
            "hashed_password": get_password_hash("admin123"),
            "created_at": "2024-01-10T09:00:00Z",
            "profile_image": "https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=150&h=150&fit=crop&crop=face",
            "department": "Library Administration",
            "phone": "+91 9876543212",
        },
        {
            "id": "admin2",
            "name": "Aarti Patel",
            "email": "aarti.patel@mmmut.ac.in",
            "role": "executive",
            "login_method": "email",
            "hashed_password": get_password_hash("exec123"),
            "created_at": "2024-02-15T14:20:00Z",
            "profile_image": "https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=150&h=150&fit=crop&crop=face",
            "department": "Information Technology",
            "year": "Final Year",
            "phone": "+91 9876543213",
        }
    ],
    "events": [
        {
            "id": "event1",
            "title": "Annual Library Week 2025",
            "description": "A week-long celebration of knowledge and learning.",
            "detailed_description": "The Annual Library Week is MMMUT's flagship academic event.",
            "start_time": "2025-09-15T09:00:00Z",
            "end_time": "2025-09-20T17:00:00Z",
            "location": "Central Library & Conference Hall, MMMUT",
            "capacity": 250,
            "category": "Academic",
            "image": "https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=500&h=300&fit=crop",
            "registration_open": True,
            "registration_deadline": "2025-09-10T23:59:59Z",
            "organizer": "Student Library Council",
            "tags": ["library", "academic", "workshop"],
            "registration_fee": 0,
            "certificates": True,
            "speakers": [{"name": "Dr. Arvind Sharma", "designation": "Director, National Digital Library"}]
        },
        {
            "id": "event2",
            "title": "Research Paper Writing Workshop",
            "description": "Master the art of academic writing.",
            "start_time": "2025-09-10T14:00:00Z",
            "end_time": "2025-09-10T18:00:00Z",
            "location": "Seminar Hall A",
            "capacity": 80,
            "category": "Workshop",
            "image": "https://images.unsplash.com/photo-1434030216411-0b793f4b4173?w=500&h=300&fit=crop",
            "registration_open": True,
            "registration_fee": 50,
            "certificates": True
        }
    ],
    "resources": [
        {
            "id": "resource1",
            "title": "Engineering Mathematics Complete Guide",
            "description": "Comprehensive study material for first and second year students.",
            "category": "Academic Notes",
            "subcategory": "Mathematics",
            "file_type": "PDF",
            "file_size": "4.7 MB",
            "downloads": 2847,
            "rating": 4.8,
            "upload_date": "2024-07-20T11:30:00Z",
            "tags": ["Mathematics", "Engineering", "Calculus"],
            "version": "3.2",
            "uploader": "Dr. A.K. Singh"
        },
        {
            "id": "resource2",
            "title": "Data Structures & Algorithms Handbook",
            "description": "Complete handbook for computer science students.",
            "category": "Programming",
            "subcategory": "Computer Science",
            "file_type": "PDF",
            "file_size": "6.3 MB",
            "downloads": 1892,
            "rating": 4.9,
            "upload_date": "2024-08-10T16:45:00Z",
            "tags": ["DSA", "Programming", "Computer Science"],
            "version": "2.1",
            "uploader": "Prof. R.K. Verma"
        }
    ],
    "library_books": [
        {
            "id": "book1",
            "title": "Introduction to Algorithms",
            "author": "Thomas H. Cormen, et al.",
            "isbn": "978-0262033848",
            "category": "Computer Science",
            "availability": "Available",
            "location": "CS Section - Shelf A4",
            "image": "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=300&h=400&fit=crop",
            "copies_total": 8,
            "copies_available": 5,
            "rating": 4.8,
            "description": "A comprehensive guide to algorithms."
        },
        {
            "id": "book2",
            "title": "Engineering Mechanics",
            "author": "R.S. Khurmi, J.K. Gupta",
            "isbn": "978-8121925785",
            "category": "Mechanical Engineering",
            "availability": "Checked Out",
            "location": "ME Section - Shelf B2",
            "due_date": "2024-09-01T00:00:00Z",
            "image": "https://images.unsplash.com/photo-1589998059171-988d887df646?w=300&h=400&fit=crop",
            "copies_total": 6,
            "copies_available": 0,
            "rating": 4.5
        }
    ],
    "announcements": [
        {
            "id": "ann1",
            "title": "Extended Library Hours During Exams",
            "content": "The Central Library will be open 24/7 during the mid-semester exams.",
            "date": "2024-08-20T10:00:00Z",
            "priority": "high",
            "author": "Dr. Rajesh Kumar Singh",
            "category": "Important Notice",
            "image": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=500&h=300&fit=crop"
        }
    ],
    "forms": [
        {
            "id": "form1",
            "title": "Event Feedback Form",
            "description": "Share your valuable feedback about the events.",
            "category": "Feedback",
            "status": "active",
            "submissions": 89,
            "fields": [
                {"name": "event_name", "type": "select", "required": True, "label": "Event Name", "options": ["Annual Library Week 2025"]},
                {"name": "rating", "type": "rating", "required": True, "label": "Overall Rating", "max": 5},
                {"name": "feedback", "type": "textarea", "required": True, "label": "Your Feedback"}
            ]
        }
    ]
}

def seed_database():
    Session = sessionmaker(bind=engine)
    session = Session()

    # Clear existing data
    session.query(User).delete()
    session.query(Event).delete()
    session.query(Resource).delete()
    session.query(LibraryBook).delete()
    session.query(Announcement).delete()
    session.query(Form).delete()
    session.commit()

    # Create a mapping from old string IDs to new UUIDs
    id_map = {}

    # Seed users
    for user_data in sample_data["users"]:
        new_id = uuid4()
        id_map[user_data["id"]] = new_id
        user = User(
            id=new_id,
            name=user_data["name"],
            email=user_data["email"],
            role=user_data["role"],
            login_method=user_data["login_method"],
            hashed_password=user_data.get("hashed_password"),
            profile_image=user_data.get("profile_image"),
            department=user_data.get("department"),
            year=user_data.get("year"),
            phone=user_data.get("phone"),
            registration_number=user_data.get("registration_number"),
            activity_score=user_data.get("activity_score", 0),
            achievements=user_data.get("achievements", [])
        )
        session.add(user)

    # Seed events
    for event_data in sample_data["events"]:
        new_id = uuid4()
        id_map[event_data["id"]] = new_id
        event = Event(
            id=new_id,
            title=event_data["title"],
            description=event_data["description"],
            detailed_description=event_data.get("detailed_description"),
            start_time=datetime.fromisoformat(event_data["start_time"].replace("Z", "")),
            end_time=datetime.fromisoformat(event_data["end_time"].replace("Z", "")),
            location=event_data["location"],
            capacity=event_data["capacity"],
            category=event_data["category"],
            image=event_data.get("image"),
            registration_open=event_data["registration_open"],
            registration_deadline=datetime.fromisoformat(event_data["registration_deadline"].replace("Z", "")) if "registration_deadline" in event_data else datetime.fromisoformat(event_data["start_time"].replace("Z", "")),
            organizer=event_data.get("organizer"),
            tags=event_data.get("tags", []),
            registration_fee=event_data["registration_fee"],
            certificates=event_data["certificates"],
            speakers=event_data.get("speakers", [])
        )
        session.add(event)

    # Seed resources
    for resource_data in sample_data["resources"]:
        new_id = uuid4()
        id_map[resource_data["id"]] = new_id
        resource = Resource(
            id=new_id,
            title=resource_data["title"],
            description=resource_data["description"],
            category=resource_data["category"],
            subcategory=resource_data.get("subcategory"),
            file_type=resource_data["file_type"],
            file_size=resource_data["file_size"],
            downloads=resource_data["downloads"],
            rating=resource_data["rating"],
            upload_date=datetime.fromisoformat(resource_data["upload_date"].replace("Z", "")),
            tags=resource_data.get("tags", []),
            version=resource_data.get("version"),
            uploader=resource_data.get("uploader")
        )
        session.add(resource)

    # Seed library books
    for book_data in sample_data["library_books"]:
        new_id = uuid4()
        id_map[book_data["id"]] = new_id
        book = LibraryBook(
            id=new_id,
            title=book_data["title"],
            author=book_data["author"],
            isbn=book_data["isbn"],
            category=book_data["category"],
            availability=book_data["availability"],
            location=book_data["location"],
            image=book_data.get("image"),
            copies_total=book_data["copies_total"],
            copies_available=book_data["copies_available"],
            rating=book_data["rating"],
            description=book_data.get("description"),
            due_date=datetime.fromisoformat(book_data["due_date"].replace("Z", "")) if book_data.get("due_date") else None
        )
        session.add(book)

    # Seed announcements
    for ann_data in sample_data["announcements"]:
        new_id = uuid4()
        id_map[ann_data["id"]] = new_id
        announcement = Announcement(
            id=new_id,
            title=ann_data["title"],
            content=ann_data["content"],
            date=datetime.fromisoformat(ann_data["date"].replace("Z", "")),
            priority=ann_data["priority"],
            author=ann_data["author"],
            category=ann_data["category"],
            image=ann_data.get("image")
        )
        session.add(announcement)

    # Seed forms
    for form_data in sample_data["forms"]:
        new_id = uuid4()
        id_map[form_data["id"]] = new_id
        form = Form(
            id=new_id,
            title=form_data["title"],
            description=form_data["description"],
            category=form_data["category"],
            status=form_data["status"],
            submissions=form_data["submissions"],
            fields=form_data["fields"]
        )
        session.add(form)

    session.commit()

    # Establish relationships
    for user_data in sample_data["users"]:
        user = session.query(User).filter_by(id=id_map[user_data["id"]]).first()
        if user:
            if "registered_events" in user_data:
                for event_id_str in user_data["registered_events"]:
                    event = session.query(Event).filter_by(id=id_map[event_id_str]).first()
                    if event:
                        user.registered_events.append(event)

            if "bookmarked_resources" in user_data:
                for resource_id_str in user_data["bookmarked_resources"]:
                    resource = session.query(Resource).filter_by(id=id_map[resource_id_str]).first()
                    if resource:
                        user.bookmarked_resources.append(resource)

    session.commit()
    session.close()
    print("Database seeded successfully!")

if __name__ == "__main__":
    # Create all tables
    Base.metadata.create_all(bind=engine)
    seed_database()
