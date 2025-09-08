from repo.db import engine, books
from sqlalchemy import insert, select, update, delete

def add_book(title: str, author: str, year: int, price: float):
    stmt = insert(books).values(title=title, author=author, year=year, price=price)
    with engine.connect() as conn:
        result = conn.execute(stmt)
        conn.commit()
        return result.inserted_primary_key[0]

def get_book(book_id: int):
    stmt = select(books).where(books.c.id == book_id)
    with engine.connect() as conn:
        return conn.execute(stmt).fetchone()

def get_books():
    stmt = select(books)
    with engine.connect() as conn:
        return conn.execute(stmt).fetchall()

def update_book(book_id: int, title: str, author: str, year: int, price: float):
    stmt = (
        update(books)
        .where(books.c.id == book_id)
        .values(title=title, author=author, year=year, price=price)
    )
    with engine.connect() as conn:
        conn.execute(stmt)
        conn.commit()

def delete_book(book_id: int):
    stmt = delete(books).where(books.c.id == book_id)
    with engine.connect() as conn:
        conn.execute(stmt)
        conn.commit()