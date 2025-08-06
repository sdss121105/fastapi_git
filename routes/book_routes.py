from fastapi import APIRouter, HTTPException
from models import Book
from database import books

router = APIRouter()
#creating obj of APIRouters()
# Get all books
@router.get("/books")
def get_books():
    return books

# Get book by Id
@router.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, details="Book not found")

# Create a book
@router.post("/books",status code=201)
def create_book(book: Book):
    for existing in books:
        if existing["id"] == book.id:
            raise HTTPException(status_code=400, details="Book with this ID already exists")
    books.append(book.dict())
    return book
 #Update a book
 @router.put("/books/{book_id}")
def update_book(book_id: int, updated_book: Book):
    for index, book in enumerate(books):
        if book["id"] == book_id:
            books[index] = updated_book.dict()
            return updated_book
    raise HTTPException(status_code=404, detail="Book not found")


#Delete a book
@router.delete("/books/{book_id}", status_code=204)
def delete_book(book_id: int):
    for index, book in enumerate(books):
        if book["id"] == book_id:
            del books[index]
            return
    raise HTTPException(status_code=404, detail="Book not found")