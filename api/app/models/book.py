from sqlalchemy import Column, Integer, String, ForeignKey

from app.helpers.database import Base
from app.models.genre import Genre

class Book(Base):
    __tablename__ = "Book"

    isbn = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String)
    no_copies = Column(Integer)
    author = Column(String)
    genre = Column(Integer, ForeignKey("genre.id"))
    genre = Column(String)

    def __init__(self, title, no_copies, author, genre):
        self.title = title
        self.no_copies = no_copies
        self.author = author
        self.genre = genre

    def __repr__(self):
        return "<isbn {}>".format(self.isbn)

    def serialize(self):
        return {
            "isbn": self.isbn,
            "title": self.title,
            "no_copies": self.no_copies,
            "author": self.author, 
            "genre": self.genre
        }