from sqlalchemy import Column, Integer, String, ForeignKey

from app.helpers.database import Base
from app.models.author import Author
from app.models.book import Book


class IntellectualProperty(Base):
    __tablename__ = "Intellectual_property"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    book_id = Column(Integer, ForeignKey("Book.id"))
    author_id = Column(Integer, ForeignKey("Author.id"))

    def __init__(self, book_id, author_id) -> None:
        self.book_id = book_id
        self.author_id = author_id

    def __repr__(self) -> String:
        return "<id {}>".format(self.id)

    def serialize(self) -> dict:
        return {
            "id": self.id,
            "book_id": self.book_id,
            "author_id": self.author_id
        }
