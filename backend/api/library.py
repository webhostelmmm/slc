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

@router.post("/books", response_model=schemas.LibraryBook, status_code=status.HTTP_201_CREATED)
def create_library_book(book: schemas.LibraryBookCreate, db: Session = Depends(get_db)):
    db_book = models.LibraryBook(**book.dict())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

@router.get("/books", response_model=List[schemas.LibraryBook])
def read_library_books(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    books = db.query(models.LibraryBook).offset(skip).limit(limit).all()
    return books

@router.get("/books/{book_id}", response_model=schemas.LibraryBook)
def read_library_book(book_id: UUID, db: Session = Depends(get_db)):
    db_book = db.query(models.LibraryBook).filter(models.LibraryBook.id == book_id).first()
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return db_book

@router.put("/books/{book_id}", response_model=schemas.LibraryBook)
def update_library_book(book_id: UUID, book: schemas.LibraryBookUpdate, db: Session = Depends(get_db)):
    db_book = db.query(models.LibraryBook).filter(models.LibraryBook.id == book_id).first()
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")

    update_data = book.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_book, key, value)

    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

@router.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_library_book(book_id: UUID, db: Session = Depends(get_db)):
    db_book = db.query(models.LibraryBook).filter(models.LibraryBook.id == book_id).first()
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    db.delete(db_book)
    db.commit()
    return
