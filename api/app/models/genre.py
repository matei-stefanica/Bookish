from sqlalchemy import Column, Integer, String

from app.helpers.database import Base

class Genre(Base):
    __tablename__ = "Genre"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String)
    min_age = Column(Integer)

    def __init__(self, name, min_age) -> None:
        self.name = name
        self.min_age = min_age

    def __repr__(self) -> String:
        return "<id {}>".format(self.id)

    def serialize(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "min_age": self.min_age
        }
