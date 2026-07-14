### API ENDPOINTS:
- POST /register -> sign up endpoint for registering new users
- POST /borrow-book/{book-id}/{user_id} -> borrow a book by a user if it is available
- GET /borrowed-books-by/user-id -> list of books borrowed by a user
- GET /books-detailed -> list of all books, including the total number of copies and the number of copies available


- GET /borrowed-books-from/user-id -> list of books borrowed to a user
- GET /penalties/{USER} -> list of penalties for a user

