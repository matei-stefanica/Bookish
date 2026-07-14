from pydantic import BaseModel

class BookCreate(BaseModel):
    title: str
    no_copies: int
    author: str
    genre_id: int