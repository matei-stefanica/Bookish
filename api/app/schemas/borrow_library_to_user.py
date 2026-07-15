from pydantic import BaseModel

class BorrowLibraryToUserCreate(BaseModel):
    book_id: int
    user_id: int

class BorrowingsDataLibraryToUser(BaseModel):
    user_id: int
