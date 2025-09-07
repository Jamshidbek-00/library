import sqlite3

def get_connection():
    return sqlite3.connect("library.db")

def init_db():
    conn = get_connection()
    cur = conn.cursor()

    books_table_create = """
        create table if not exists books(
            id integer primary key autoincrement,
            title text not null,
            author text not null,
            year integer not null,
            price real not null
        );
    """

    cur.execute(books_table_create)
    conn.commit()
    cur.close()
    conn.close()