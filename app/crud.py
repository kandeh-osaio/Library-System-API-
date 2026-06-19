from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from . import models, schemas
from datetime import date
from sqlalchemy import or_

# Authors
async def get_author(db: AsyncSession, author_id: int):
    result = await db.execute(
        select(models.Author).options(selectinload(models.Author.books)).filter(models.Author.id == author_id)
    )
    return result.scalars().first()

async def get_authors(db: AsyncSession, skip: int = 0, limit: int = 100):
    result = await db.execute(select(models.Author).offset(skip).limit(limit))
    return result.scalars().all()

async def create_author(db: AsyncSession, author: schemas.AuthorCreate):
    db_author = models.Author(**author.model_dump())
    db.add(db_author)
    await db.commit()
    await db.refresh(db_author)
    return db_author

# Books
async def get_book(db: AsyncSession, book_id: int):
    result = await db.execute(
        select(models.Book).options(selectinload(models.Book.author)).filter(models.Book.id == book_id)
    )
    return result.scalars().first()

async def get_books(db: AsyncSession, skip: int = 0, limit: int = 100):
    result = await db.execute(select(models.Book).offset(skip).limit(limit))
    return result.scalars().all()

async def create_book(db: AsyncSession, book: schemas.BookCreate):
    db_book = models.Book(**book.model_dump())
    db.add(db_book)
    await db.commit()
    await db.refresh(db_book)
    return db_book

async def search_books(db: AsyncSession, query: str):
    stmt = select(models.Book).join(models.Author).filter(
        or_(
            models.Book.title.ilike(f"%{query}%"),
            models.Author.name.ilike(f"%{query}%")
        )
    )
    result = await db.execute(stmt)
    return result.scalars().all()

# Members
async def get_member(db: AsyncSession, member_id: int):
    result = await db.execute(select(models.Member).filter(models.Member.id == member_id))
    return result.scalars().first()

async def create_member(db: AsyncSession, member: schemas.MemberCreate):
    db_member = models.Member(**member.model_dump())
    db.add(db_member)
    await db.commit()
    await db.refresh(db_member)
    return db_member

# Loans
async def borrow_book(db: AsyncSession, book_id: int, member_id: int, due_date: date):
    # Create a new loan
    db_loan = models.Loan(
        book_id=book_id,
        member_id=member_id,
        loan_date=date.today(),
        due_date=due_date
    )
    db.add(db_loan)
    await db.commit()
    await db.refresh(db_loan)
    return db_loan

async def return_book(db: AsyncSession, loan_id: int):
    result = await db.execute(select(models.Loan).filter(models.Loan.id == loan_id))
    db_loan = result.scalars().first()
    if db_loan and db_loan.return_date is None:
        db_loan.return_date = date.today()
        await db.commit()
        await db.refresh(db_loan)
    return db_loan

async def get_overdue_books(db: AsyncSession):
    today = date.today()
    stmt = select(models.Loan).options(selectinload(models.Loan.book), selectinload(models.Loan.member)).filter(
        models.Loan.return_date == None,
        models.Loan.due_date < today
    )
    result = await db.execute(stmt)
    return result.scalars().all()
