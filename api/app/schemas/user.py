from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    surname: int
    token: str
