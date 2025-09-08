from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, Float

DATABASE_URL = "sqlite:///dev.db"

engine = create_engine(DATABASE_URL, echo=True)
metadata = MetaData()

books = Table(
    "books",
    metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("title", String, nullable=False),
    Column("author", String),
    Column("year", Integer),
    Column("price", Float),
)

def init_db():
    metadata.create_all(engine)