from fastapi import FastAPI

app = FastAPI()

BOOKS = [{"title": "Title One", "author": "Author One", "subject": "Subject One"}, 
          {"title": "Title Two", "author": "Author Two", "subject": "Subject Two"},
          {"title": "Title Three", "author": "Author Three", "subject": "Subject Three"}]
           


@app.get("/api-endpoint")
async def first_api():
    return {"message": "Yerni is learning FastAPI!"}


@app.get("/books")
async def first_api():
    return {"books": BOOKS}

@app.get("/books/{book_title}")
async def read_book(book_title: str):
    for book in BOOKS:
        if book.get("title").casefold() == book_title.casefold():
            return book