from sqlalchemy import Column, Integer, String

from app.helpers.database import Base

class Penalties(Base):
    __tablename__ = "Penalty"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String)
    days_of_ban = Column(Integer)
    reason = Column(String)

    def __init__(self, name : str, days_of_ban : int, reason : str) -> None:
        self.name = name
        self.days_of_ban = days_of_ban
        self.reason = reason

    def __repr__(self) -> String:
        return "<penalty {}>".format(self.id)

