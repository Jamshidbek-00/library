from repo.db import get_connection

def add_book(title: str, author: str, year: int, price: float):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("insert into books(title, author, year, price) values(?, ?, ?, ?)", (title, author, year, price))
    book_id = cur.lastrowid
    conn.commit()
    cur.close()
    conn.close()
    return book_id

def get_book(book_id: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("select * from books where id = ?", (book_id,))
    result = cur.fetchone()
    cur.close()
    conn.close()
    return result

def get_books():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("select * from books")
    result = cur.fetchall()
    cur.close()
    conn.close()
    return result

def update_book(book_id: int, title: str, author: str, year: int, price: float):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("update books set title = ?, author = ?, year = ?, price = ? where id = ?", (title, author, year, price, book_id))
    conn.commit()
    cur.close()
    conn.close()

def delete_book(book_id: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("delete from books where id = ?", (book_id,))
    conn.commit()
    cur.close()
    conn.close()