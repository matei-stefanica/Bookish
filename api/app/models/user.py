from sqlalchemy import Column, Integer, String

from app.helpers.database import Base

class User(Base):
    __tablename__ = "User"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String)
    surname = Column(String)
    token = Column(String)

    def __init__(self, name : str, surname : str, token : str) -> None:
        self.name = name
        self.surname = surname
        self.token = token

    def __repr__(self) -> String:
        return "<user {}>".format(self.id)
