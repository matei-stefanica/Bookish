from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    surname: str
    token: str
