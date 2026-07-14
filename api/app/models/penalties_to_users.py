from sqlalchemy import Column, Integer, String, ForeignKey

from app.helpers.database import Base
from app.models.penalties import Penalties
from app.models.borrow_library_to_user import Borrow_library_to_user

class PenaltiesToUsers(Base):
    __tablename__ = "Penalties_To_Users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    borrow = Column(Integer)
    penalty = Column(Integer)

    def __init__(self, borrow, penalty):
        self.borrow = borrow
        self.penalty = penalty

    def __repr__(self):
        return "<id {}>".format(self.id)

    def serialize(self):
        return {
            "id": self.id,
            "borrow": self.borrow,
            "penalty": self.penalty
        }