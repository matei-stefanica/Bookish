from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session as SessionType
from sqlalchemy import text

from datetime import datetime, timedelta

from app.dependencies import get_db
from app.schemas.example import ExampleCreate
from app.models.example import Example
 
from app.models.book import Book
from app.schemas.book import BookCreate, BookPublicInfo, BookAllinfo

from app.models.genre import Genre
from app.schemas.genre import GenreCreate

from app.models.user import User
from app.schemas.user import UserCreate

from app.models.borrow_library_to_user import Borrow_library_to_user
from app.schemas.borrow_library_to_user import BorrowLibraryToUserCreate

from app.models.author import Author
from app.schemas.author import AuthorCreate

from app.models.intellectual_property import IntellectualProperty
from app.schemas.intellectual_property import IntellectualPropertyCreate




router = APIRouter(tags=["health"])

@router.get("/health")
def health_check() -> dict:
    return {"status": "ok"}

@router.post("/example", response_model=ExampleCreate)
def create_example(example: ExampleCreate, db: SessionType = Depends(get_db)) -> ExampleCreate:
    db_example = Example(example_field_1=example.example_field_1, example_field_2=example.example_field_2)
    db.add(db_example)
    db.commit()
    db.refresh(db_example)
    return db_example

@router.post("/genre", response_model=GenreCreate)
def create_genre(genre: GenreCreate, db: SessionType = Depends(get_db)) -> GenreCreate:
    db_genre = Genre(name=genre.name, min_age=genre.min_age)
    db.add(db_genre)
    db.commit()
    db.refresh(db_genre)
    return db_genre

@router.post("/book", response_model=BookCreate)
def create_book(book: BookCreate, db: SessionType = Depends(get_db)) -> BookCreate:
    db_book = Book(isbn=book.isbn, title=book.title, number_of_copies=book.number_of_copies, author=book.author, genre_id=book.genre_id)
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

@router.get("/book", response_model=list[BookPublicInfo])
def get_books(db: SessionType = Depends(get_db)):
    result = db.query(Book).all()
    return result

@router.post("/user", response_model=UserCreate)
def create_user(user: UserCreate, db: SessionType = Depends(get_db)) -> UserCreate:
    db_user = User(name=user.name, surname=user.surname, token=user.token)
    # TODO: add logic for generating token
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


@router.post("/borrow", response_model=BorrowLibraryToUserCreate)
def create_user(borrow: BorrowLibraryToUserCreate, db: SessionType = Depends(get_db)) -> BorrowLibraryToUserCreate:
    total_number_of_copies = db.query(Book).filter(Book.id == borrow.book_id).first().number_of_copies
    number_of_borrowed_copies = len(db.query(Borrow_library_to_user).filter(Book.id == borrow.book_id).all())
    if (total_number_of_copies - number_of_borrowed_copies > 0):
        db_borrow = Borrow_library_to_user(book_id=borrow.book_id, user_id=borrow.user_id, start_date=datetime.today(), due_date=datetime.today() + timedelta(days=21))
        db.add(db_borrow)
        db.commit()
        db.refresh(db_borrow)
        return db_borrow
    else:
        raise HTTPException(status_code=202, detail="Not enough copies")

@router.get("/borrows-to-users/{user_id}", response_model=list[str])
def return_user_data(user_id : int, db: SessionType = Depends(get_db)):
    books_borrowed_by_user = db.query(Borrow_library_to_user).filter(Borrow_library_to_user.user_id == user_id).all()
    ids_of_books_borrowed_by_user = [book.book_id for book in books_borrowed_by_user]
    book_titles = []
    for id in ids_of_books_borrowed_by_user:
        book_titles.append(db.query(Book).filter(Book.id == id).first().title)
    return book_titles

@router.get("/list-books")
def return_all_books(db: SessionType = Depends(get_db), response_model=list[BookAllinfo]):
    all_books = db.query(Book).all()
    information_about_all_books = []
    for book in all_books:
        number_of_borrowed_copies = len(db.query(Borrow_library_to_user).filter(Borrow_library_to_user.book_id == book.id).all())
        number_of_copies_available = book.number_of_copies - number_of_borrowed_copies
        information_about_books = BookAllinfo(isbn=book.isbn, title=book.title, number_of_copies=book.number_of_copies, number_of_available_copies=number_of_copies_available, author = book.author, genre_id = book.genre_id)
        information_about_all_books.append(information_about_books)
    return information_about_all_books

@router.post("/author", response_model=AuthorCreate)
def create_author(author: AuthorCreate, db: SessionType = Depends(get_db)) -> AuthorCreate:
    db_author = Author(name=author.name, surname=author.surname)
    db.add(db_author)
    db.commit()
    db.refresh(db_author)
    return db_author

@router.post("/intellectual-property", response_model=IntellectualPropertyCreate)
def create_intellectual_propertyr(intellectual_property: IntellectualPropertyCreate, db: SessionType = Depends(get_db)) -> IntellectualPropertyCreate:
    if db.query(Book).filter(Book.id == intellectual_property.book_id).first() is not None \
                and db.query(Author).filter(Author.id == intellectual_property.author_id).first() is not None:
        db_intellectual_property = IntellectualProperty(book_id=intellectual_property.book_id, author_id=intellectual_property.author_id)
        db.add(db_intellectual_property)
        db.commit()
        db.refresh(db_intellectual_property)
        return db_intellectual_property
    else:
        raise HTTPException(status_code=400, detail="Book or author doesn't exist")
        
