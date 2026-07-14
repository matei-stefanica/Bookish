from sqlalchemy import Column, Integer, String, Date, ForeignKey

from app.helpers.database import Base
from app.models.book import Book
from app.models.user import User

class BorrowUsersToLibrary(Base):
    __tablename__ = "Borrow_Users_To_Library"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    book_id = Column(Integer, ForeignKey("Book.id"))
    user_id = Column(Integer, ForeignKey("User.id"))
    start_date = Column(Date)
    due_date = Column(Date)

    def __init__(self, book_id, user_id, start_date, due_date) -> None:
        self.book_id = book_id
        self.user_id = user_id
        self.start_date = start_date
        self.due_date = due_date

    def __repr__(self) -> String:
        return "<id {}>".format(self.id)

    def serialize(self) -> dict:
        return {
            "id": self.id,
            "book_id": self.book_id,
            "user_id": self.user_id,
            "start_date": self.start_date,
            "due_date": self.due_date
        }
