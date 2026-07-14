from sqlalchemy import Column, Integer, String, Date, ForeignKey

from app.helpers.database import Base
from app.models.user import User
from app.models.book import Book

class Borrow_library_to_user(Base):
    __tablename__ = "Borrow_library_to_user"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    book_id = Column(Integer, ForeignKey("Book.id"))
    user_id = Column(Integer, ForeignKey("User.id"))
    start_date = Column(Date)
    due_date = Column(Date)

    def __init__(self, book_id : int, user_id : int, start_date : Date, due_date : Date) -> None:
        self.book_id = book_id
        self.user_id = user_id
        self.start_date = start_date
        self.due_date = due_date

    def __repr__(self) -> String:
        return "<borrow library to user: id {}>".format(self.id)

