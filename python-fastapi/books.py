from fastapi import Body, FastAPI

app = FastAPI()

BOOKS = [{"title": "Title One", "author": "Author One", "subject": "maths"}, 
          {"title": "Title Two", "author": "Author Two", "subject": "science"},
          {"title": "Title Three", "author": "Author Three", "subject": "science"}]
           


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

@app.get("/books/")
async def read_by_subject(subject: str):
    books_list = []
    for book in BOOKS:
        if book.get('subject').casefold() == subject.casefold():
            books_list.append(book)

    return books_list

@app.get("/books/{book_author}/")
async def read_author_by_subject(book_author: str, subject: str):
    books_list = []
    for book in BOOKS:
        if book.get('author').casefold() == book_author.casefold() \
                and book.get('subject').casefold() == subject.casefold():
            books_list.append(book)

    return books_list

@app.post("/books/create_book")
async def create_book(new_book = Body()):
    BOOKS.append(new_book)

@app.put("/books/update_book")
async def update_book(update_book = Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get("title").casefold() == update_book.get("title").casefold():
            BOOKS[i] = update_book

@app.delete("/books/delete_book/{book_title}")
async def delete_book(book_title: str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get("title").casefold() == book_title.casefold():
            BOOKS.pop(i)
        break


