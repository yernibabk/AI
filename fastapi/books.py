from typing import Optional

from fastapi import Body, FastAPI, Path, Query, HTTPException
from pydantic import BaseModel, Field
from starlette import status

app = FastAPI()

class Book:
    id: int
    title: str 
    author: str 
    description : str 
    rating : int
    published_date: int 

    def __init__(self, id, title, author, description, rating, published_date): 
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating
        self.published_date = published_date


class BookRequest(BaseModel):
    id: Optional[int] = Field(description = 'ID is not needed on create', default=None)
    title: str = Field(min_length = 3)
    author: str = Field(min_length = 1)
    description : str = Field(min_length = 1, max_length = 100)
    rating : int = Field(gt =0, lt=6)
    published_date: int = Field(gt = 1999, lt = 2030)

    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "A new book",
                "author": "coding wiht yerni",
                "description" : "A new description",
                "rating": 5,
                "published_date": 2027

            }
        }
    }


BOOKS = [
    Book(1,"computers", "codingwithYerni", "this is good book", 5, 2013),
    Book(2,"computer science", "codingwithYerni", "this is good book too", 4, 2015),
    Book(3,"computer science2", "codingwithYerni2", "this is good book too", 4, 2015),
    ]



@app.get("/books", status_code = status.HTTP_200_OK)
async def get_all_books():
    return BOOKS


@app.get("/books/" , status_code = status.HTTP_200_OK)
async def get_book_by_rating(bookRating : int = Query(gt = 1)):
    rating_books = []
    for book in BOOKS:
        if book.rating == bookRating:
            rating_books.append(book)

    return rating_books

@app.put("/books/update_book", status_code = status.HTTP_204_NO_CONTENT)
async def update_book(updateBook: BookRequest):
    book_change = False 
    for i in range(len(BOOKS)):
        if BOOKS[i].id == updateBook.id:
            BOOKS[i] = updateBook
            book_change = True

    if not book_change:
        raise HTTPException(status_code = 404, detail = 'Item not found')

@app.get("/books/published_book")
async def publised_year_book(published_year: int = Query(gt = 1999, lt = 2030)):
    published_year_books = []
    for i in range(len(BOOKS)):
        if BOOKS[i].published_date == published_year:
            published_year_books.append(BOOKS[i])

    return published_year_books

@app.post("/create_book", status_code = status.HTTP_201_CREATED)
async def create_book(book_request : BookRequest):
    new_book = Book(**book_request.dict())
    #new_book = Book(**book_request.model_dump())//based on pydantic version.
    print(type(new_book))
    BOOKS.append(find_book_id(new_book))

def find_book_id(book: Book):
    book.id = 1 if len(BOOKS) == 0 else BOOKS[-1].id + 1
    return book

@app.delete("/book/{book_id}" , status_code = status.HTTP_204_NO_CONTENT)
async def deleteBook(book_id: int = Path(gt = 0)):
    book_change = False 
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book_id:
            book_change = True
            BOOKS.pop(i)
            break

    if not book_change:
        raise HTTPException(status_code = 404, detail = 'Item not found')
        
    



