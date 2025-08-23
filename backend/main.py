from fastapi import FastAPI
from .database import engine
from . import models
from .api import auth
from .api import events
from .api import resources
from .api import library
from .api import announcements
from .api import forms
from .api import users

# Create the database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="SLC MMMUT API")

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(users.router, prefix="/api/users", tags=["Users"])
app.include_router(events.router, prefix="/api/events", tags=["Events"])
app.include_router(resources.router, prefix="/api/resources", tags=["Resources"])
app.include_router(library.router, prefix="/api/library", tags=["Library"])
app.include_router(announcements.router, prefix="/api/announcements", tags=["Announcements"])
app.include_router(forms.router, prefix="/api/forms", tags=["Forms"])


@app.get("/")
def read_root():
    return {"message": "Welcome to the SLC MMMUT API"}
