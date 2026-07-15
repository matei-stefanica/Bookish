from pydantic import BaseModel

class IntellectualPropertyCreate(BaseModel):
    book_id: int
    author_id: int