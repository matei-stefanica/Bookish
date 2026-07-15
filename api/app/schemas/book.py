from pydantic import BaseModel

class BookCreate(BaseModel):
    isbn: int
    title: str
    number_of_copies: int
    author: str
    genre_id: int

class BookPublicInfo(BaseModel):
    isbn: int
    title: str
    author: str
    genre_id: int

class BookAllinfo(BaseModel):
    isbn: int
    title: str
    number_of_copies: int
    number_of_available_copies: int
    author: str
    genre_id: int