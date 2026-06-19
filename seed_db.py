import asyncio
from datetime import date
from sqlalchemy.future import select
from app.database import SessionLocal, engine, Base
from app import models

async def seed_data():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with SessionLocal() as db:
        # Check if authors exist
        result = await db.execute(select(models.Author))
        if result.scalars().first():
            print("Database already has data. Skipping seed.")
            return

        # Add Authors
        author1 = models.Author(name="J.K. Rowling", bio="English author, best known for the Harry Potter series.")
        author2 = models.Author(name="George R.R. Martin", bio="American novelist and short story writer in the fantasy, horror, and science fiction genres.")
        db.add_all([author1, author2])
        await db.commit()
        await db.refresh(author1)
        await db.refresh(author2)

        # Add Books
        book1 = models.Book(
            title="Harry Potter and the Sorcerer's Stone", 
            isbn="9780590353427", 
            author_id=author1.id,
            description="The first novel in the Harry Potter series."
        )
        book2 = models.Book(
            title="A Game of Thrones", 
            isbn="9780553103540", 
            author_id=author2.id,
            description="The first novel in A Song of Ice and Fire."
        )
        db.add_all([book1, book2])
        await db.commit()

        # Add Members
        member1 = models.Member(
            fullname="John Doe", 
            email="john@example.com", 
            membership_date=date(2025, 1, 1)
        )
        db.add(member1)
        await db.commit()

        print("Successfully seeded initial data!")

if __name__ == "__main__":
    asyncio.run(seed_data())
