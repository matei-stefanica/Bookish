from sqlalchemy import Column, Integer, String

from app.helpers.database import Base

class Penalties(Base):
    __tablename__ = "Penalty"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String)
    days_of_ban = Column(Integer)
    reason = Column(String)

    def __init__(self, name, days_of_ban, reason) -> None:
        self.name = name
        self.days_of_ban = days_of_ban
        self.reason = reason

    def __repr__(self) -> String:
        return "<id {}>".format(self.id)

    def serialize(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "days_of_ban": self.days_of_ban,
            "reason": self.reason
        }
