from sqlalchemy import Column, Integer, String, ForeignKey

from app.helpers.database import Base
from app.models.author import Author
from app.models.book import Book


class IntellectualProperty(Base):
    __tablename__ = "Intellectual_property"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    book = Column(String)
    author = Column(String)

    def __init__(self, book, author):
        self.book = book
        self.author = author

    def __repr__(self):
        return "<id {}>".format(self.id)

    def serialize(self):
        return {
            "id": self.id,
            "book": self.book,
            "author": self.author
        }