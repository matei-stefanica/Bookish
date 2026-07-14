from sqlalchemy import Column, Integer, String, ForeignKey

from app.helpers.database import Base
from app.models.penalties import Penalties
from app.models.borrow_library_to_user import Borrow_library_to_user

class PenaltiesToUsers(Base):
    __tablename__ = "Penalties_To_Users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    borrow_id = Column(Integer, ForeignKey("Borrow_library_to_user.id"))
    penalty_id = Column(Integer, ForeignKey("Penalty.id"))

    def __init__(self, borrow_id : int, penalty_id : int) -> None:
        self.borrow_id = borrow_id
        self.penalty_id = penalty_id

    def __repr__(self) -> String:
        return "<penalty to users {}>".format(self.id)

