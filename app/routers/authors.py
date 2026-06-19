from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from .. import crud, schemas, database

router = APIRouter(
    prefix="/authors",
    tags=["authors"],
)

@router.post("/", response_model=schemas.Author)
async def create_author(author: schemas.AuthorCreate, db: AsyncSession = Depends(database.get_db)):
    return await crud.create_author(db=db, author=author)

@router.get("/", response_model=List[schemas.Author])
async def read_authors(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(database.get_db)):
    authors = await crud.get_authors(db, skip=skip, limit=limit)
    return authors

@router.get("/{author_id}", response_model=schemas.AuthorWithBooks)
async def read_author(author_id: int, db: AsyncSession = Depends(database.get_db)):
    db_author = await crud.get_author(db, author_id=author_id)
    if db_author is None:
        raise HTTPException(status_code=404, detail="Author not found")
    return db_author
