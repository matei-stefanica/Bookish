from pydantic import BaseModel

class GenreCreate(BaseModel):
    name: str
    min_age: int
