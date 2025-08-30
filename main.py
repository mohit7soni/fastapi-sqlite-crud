# we are going to connect all our crud oprton and our fastapi application to a database
# so longer we are going to use the in memory list to store our books
# so we are going to create a database.py using sql alchemy and sqlite is a requirement for this 

from fastapi import FastAPI, HTTPException, Depends 
from pydantic import BaseModel, Field 
import models 
from database import engine, SessionLocal   # ✅ fixed name
from sqlalchemy.orm import Session

app = FastAPI()
models.Base.metadata.create_all(bind=engine)  # this will create the database and tables 

def get_db():  # this will create a new session for each request and close it once the request is finished 
    db = SessionLocal()
    try: 
        yield db   # ✅ corrected
    finally: 
        db.close()

# Global storage 
BOOKS = [] 

class Book(BaseModel): 
    title: str = Field(min_length=1, max_length=100) 
    author: str = Field(min_length=1, max_length=100)
    description: str = Field(default=None, min_length=1, max_length=100) 
    rating: int = Field(gt=-1, lt=101)


@app.get("/")
def read_api(db: Session = Depends(get_db)):  # we did this argument because we need to access the database session in our endpoint 
    return db.query(models.Books).all()
        

@app.post("/")
def create_book(book: Book, db: Session = Depends(get_db)): 
    book_model = models.Books(   # ✅ fixed object creation
        title=book.title,
        author=book.author,
        description=book.description,
        rating=book.rating
    )
    db.add(book_model)   # ✅ fixed variable name
    db.commit()
    db.refresh(book_model)
    return book_model
        

@app.put("/{book_id}") 
def update_book(book_id: int, updated_book: Book, db: Session = Depends(get_db)):
    book_model = db.query(models.Books).filter(models.Books.id == book_id).first()
        
    if book_model is None:
        raise HTTPException(
            status_code=404, 
            detail=f"ID {book_id} : Book not found"
        )

    book_model.title = updated_book.title
    book_model.author = updated_book.author
    book_model.description = updated_book.description  
    book_model.rating = updated_book.rating
    
    db.add(book_model)
    db.commit()
    db.refresh(book_model)
    
    return book_model
       

@app.delete("/{book_id}") 
def delete_book(book_id: int, db: Session = Depends(get_db)): 
    book_model = db.query(models.Books).filter(models.Books.id == book_id).first()

    if book_model is None:
        raise HTTPException(
            status_code=404, 
            detail=f"ID {book_id} : Book not found"
        )

    db.delete(book_model)
    db.commit()
    
    return {"detail": f"ID {book_id} : Book deleted"}
