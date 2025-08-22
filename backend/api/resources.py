from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID
from .. import schemas, models
from ..database import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Placeholder for current user dependency
def get_current_user(db: Session = Depends(get_db)):
    # For now, return a dummy user. This will be replaced with real auth logic.
    return db.query(models.User).first()

@router.post("/", response_model=schemas.Resource, status_code=status.HTTP_201_CREATED)
def create_resource(resource: schemas.ResourceCreate, db: Session = Depends(get_db)):
    db_resource = models.Resource(**resource.dict())
    db.add(db_resource)
    db.commit()
    db.refresh(db_resource)
    return db_resource

@router.get("/", response_model=List[schemas.Resource])
def read_resources(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    resources = db.query(models.Resource).offset(skip).limit(limit).all()
    return resources

@router.get("/{resource_id}", response_model=schemas.Resource)
def read_resource(resource_id: UUID, db: Session = Depends(get_db)):
    db_resource = db.query(models.Resource).filter(models.Resource.id == resource_id).first()
    if db_resource is None:
        raise HTTPException(status_code=404, detail="Resource not found")
    return db_resource

@router.put("/{resource_id}", response_model=schemas.Resource)
def update_resource(resource_id: UUID, resource: schemas.ResourceUpdate, db: Session = Depends(get_db)):
    db_resource = db.query(models.Resource).filter(models.Resource.id == resource_id).first()
    if db_resource is None:
        raise HTTPException(status_code=404, detail="Resource not found")

    update_data = resource.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_resource, key, value)

    db.add(db_resource)
    db.commit()
    db.refresh(db_resource)
    return db_resource

@router.delete("/{resource_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_resource(resource_id: UUID, db: Session = Depends(get_db)):
    db_resource = db.query(models.Resource).filter(models.Resource.id == resource_id).first()
    if db_resource is None:
        raise HTTPException(status_code=404, detail="Resource not found")
    db.delete(db_resource)
    db.commit()
    return

@router.post("/{resource_id}/bookmark", response_model=schemas.Resource)
def bookmark_resource(resource_id: UUID, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    db_resource = db.query(models.Resource).filter(models.Resource.id == resource_id).first()
    if not db_resource:
        raise HTTPException(status_code=404, detail="Resource not found")

    if current_user in db_resource.bookmarked_by:
        db_resource.bookmarked_by.remove(current_user)
    else:
        db_resource.bookmarked_by.append(current_user)

    db.commit()
    db.refresh(db_resource)
    return db_resource
