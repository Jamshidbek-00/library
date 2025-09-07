import uvicorn
from fastapi import FastAPI
from apis.books_api import book_router
from repo.db import init_db

init_db()

app = FastAPI()
app.include_router(book_router)

uvicorn.run(app, port=8003)