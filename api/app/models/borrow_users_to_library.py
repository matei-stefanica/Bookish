from sqlalchemy import Column, Integer, String, Date, ForeignKey

from app.helpers.database import Base
from app.models.book import Book
from app.models.user import User

class BorrowUsersToLibrary(Base):
    __tablename__ = "Borrow_Users_To_Library"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    book = Column(String)
    user = Column(Integer)
    start_date = Column(Date)
    due_date = Column(Date)

    def __init__(self, book, user, start_date, due_date):
        self.book = book
        self.user = user
        self.start_date = start_date
        self.due_date = due_date

    def __repr__(self):
        return "<id {}>".format(self.id)

    def serialize(self):
        return {
            "id": self.id,
            "book": self.book,
            "user": self.user,
            "start_date": self.start_date,
            "due_date": self.due_date
        }