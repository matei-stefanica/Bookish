from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session as SessionType
from sqlalchemy import text

from app.dependencies import get_db
from app.schemas.example import ExampleCreate
from app.models.example import Example
 
from app.models.book import Book
from app.schemas.book import BookCreate, BookUserForm

from app.models.genre import Genre
from app.schemas.genre import GenreCreate

router = APIRouter(tags=["health"])

@router.get("/health")
def health_check() -> dict:
    return {"status": "ok"}

@router.post("/example", response_model=ExampleCreate)
def create_example(example: ExampleCreate, db: SessionType = Depends(get_db)) -> Example:
    db_example = Example(example_field_1=example.example_field_1, example_field_2=example.example_field_2)
    db.add(db_example)
    db.commit()
    db.refresh(db_example)
    return db_example

@router.post("/genre", response_model=GenreCreate)
def create_genre(genre: GenreCreate, db: SessionType = Depends(get_db)) -> Genre:
    db_genre = Genre(name=genre.name, min_age=genre.min_age)
    db.add(db_genre)
    db.commit()
    db.refresh(db_genre)
    return db_genre

@router.post("/book", response_model=BookCreate)
def create_book(book: BookCreate, db: SessionType = Depends(get_db)) -> Book:
    db_book = Book(isbn=book.isbn, title=book.title, number_of_copies=book.number_of_copies, author=book.author, genre_id=book.genre_id)
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

@router.get("/book", response_model=list[BookUserForm])
def get_books(db: SessionType = Depends(get_db)):
    result = db.query(Book).all()
    return result
