from fastapi import APIRouter
from models.book import Book, BookResponse
from repo import book_repo

book_router = APIRouter(prefix="/books")

@book_router.post("/", response_model=BookResponse)
def create_book(book: Book):
    book_id = book_repo.add_book(book.title, book.author, book.year, book.price)
    return BookResponse(id=book_id, title=book.title, author=book.author, year=book.year, price=book.price)

@book_router.get("/{id}", response_model=BookResponse)
def get_book(id: int):
    book_tuple = book_repo.get_book(id)
    if book_tuple:
        return BookResponse(id=book_tuple[0], title=book_tuple[1], author=book_tuple[2], year=book_tuple[3], price=book_tuple[4])
    return None

@book_router.get("/")
def get_all_books():
    books_tuples = book_repo.get_books()
    return [BookResponse(id=row[0], title=row[1], author=row[2], year=row[3], price=row[4]) for row in books_tuples]

@book_router.put("/{id}", response_model=BookResponse)
def update_book(id: int, book: Book):
    book_repo.update_book(id, book.title, book.author, book.year, book.price)
    return BookResponse(id=id, title=book.title, author=book.author, year=book.year, price=book.price)

@book_router.delete("/{id}")
def delete_book(id: int):
    book_repo.delete_book(id)
    return {"deleted_id": id}