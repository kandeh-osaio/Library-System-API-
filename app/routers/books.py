from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from datetime import date, timedelta
from .. import crud, schemas, database

router = APIRouter(
    prefix="/books",
    tags=["books"],
)

@router.post("/", response_model=schemas.Book)
async def create_book(book: schemas.BookCreate, db: AsyncSession = Depends(database.get_db)):
    return await crud.create_book(db=db, book=book)

@router.get("/search", response_model=List[schemas.Book])
async def search_books(q: str = Query(..., description="Search query for title or author name"), db: AsyncSession = Depends(database.get_db)):
    books = await crud.search_books(db, query=q)
    return books

@router.get("/overdue", response_model=List[schemas.Loan])
async def get_overdue_books(db: AsyncSession = Depends(database.get_db)):
    loans = await crud.get_overdue_books(db)
    return loans

@router.get("/", response_model=List[schemas.Book])
async def read_books(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(database.get_db)):
    books = await crud.get_books(db, skip=skip, limit=limit)
    return books

@router.get("/{book_id}", response_model=schemas.BookWithAuthor)
async def read_book(book_id: int, db: AsyncSession = Depends(database.get_db)):
    db_book = await crud.get_book(db, book_id=book_id)
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return db_book

@router.post("/{book_id}/borrow", response_model=schemas.Loan)
async def borrow_book(
    book_id: int, 
    member_id: int = Query(...), 
    days: int = Query(14, description="Days to borrow"), 
    db: AsyncSession = Depends(database.get_db)
):
    due_date = date.today() + timedelta(days=days)
    loan = await crud.borrow_book(db, book_id=book_id, member_id=member_id, due_date=due_date)
    return loan

@router.post("/return/{loan_id}", response_model=schemas.Loan)
async def return_book(loan_id: int, db: AsyncSession = Depends(database.get_db)):
    loan = await crud.return_book(db, loan_id=loan_id)
    if not loan:
        raise HTTPException(status_code=404, detail="Loan not found")
    return loan
