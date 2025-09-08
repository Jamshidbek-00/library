from fastapi import APIRouter
from models.book import Book, BookResponse
from repo import book_repo

book_router = APIRouter(prefix="/books")

@book_router.post("/", response_model=BookResponse)
def create_book(book: Book):
    book_id = book_repo.add_book(book.title, book.author, book.year, book.price)
    return BookResponse(id=book_id, **book.dict())

@book_router.get("/{id}", response_model=BookResponse)
def get_book(id: int):
    row = book_repo.get_book(id)
    return BookResponse(id=row.id, title=row.title, author=row.author, year=row.year, price=row.price)

@book_router.get("/")
def get_all_books():
    rows = book_repo.get_books()
    return [BookResponse(id=row.id, title=row.title, author=row.author, year=row.year, price=row.price) for row in rows]

@book_router.put("/{id}", response_model=BookResponse)
def update_book(id: int, book: Book):
    book_repo.update_book(id, book.title, book.author, book.year, book.price)
    return BookResponse(id=id, **book.dict())

@book_router.delete("/{id}")
def delete_book(id: int):
    book_repo.delete_book(id)
    return {"deleted_id": id}