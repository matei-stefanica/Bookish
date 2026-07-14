from sqlalchemy import Column, Integer, String, ForeignKey

from app.helpers.database import Base
from app.models.genre import Genre

class Book(Base):
    __tablename__ = "Book"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    isbn = Column(Integer)
    title = Column(String)
    number_of_copies = Column(Integer)
    author = Column(String)
    genre_id = Column(Integer, ForeignKey("Genre.id"))

    def __init__(self, isbn, title, number_of_copies, author, genre_id) -> None:
        self.isbn = isbn
        self.title = title
        self.number_of_copies = number_of_copies
        self.author = author
        self.genre_id = genre_id

    def __repr__(self) -> String:
        return "<isbn {}>".format(self.isbn)

    def serialize(self) -> dict:
        return {
            "id": self.id,
            "isbn": self.isbn,
            "title": self.title,
            "number_of_copies": self.number_of_copies,
            "author": self.author, 
            "genre_id": self.genre_id
        }
