from fastapi import FastAPI
from contextlib import asynccontextmanager
from .database import engine, Base
from .routers import books, authors

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create database tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(
    title="Library Management System",
    description="A modern FastAPI framework for managing a library's books, authors, and members.",
    version="1.0.0",
    lifespan=lifespan
)

# Include routers
app.include_router(books.router)
app.include_router(authors.router)

@app.get("/")
async def root():
    return {
        "message": "Welcome to the Library Management System API",
        "docs": "/docs"
    }
