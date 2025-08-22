from fastapi import FastAPI
from .database import engine
from . import models
from .api import auth as auth_router

# Create the database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="SLC MMMUT API")

# Include routers
app.include_router(auth_router.router, prefix="/api/auth", tags=["Authentication"])


@app.get("/")
def read_root():
    return {"message": "Welcome to the SLC MMMUT API"}
