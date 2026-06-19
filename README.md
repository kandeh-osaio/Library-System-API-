# Library System API

This is a modern, asynchronous FastAPI application for managing a library's books, authors, members, and loans.

## Features

* **Books Management**: Add, list, search, and view detailed book information.
* **Authors Management**: Add authors and list their books.
* **Borrowing System**: Members can borrow and return books.
* **Loan Tracking**: Track overdue books and loan statuses.
* **Asynchronous Database**: Uses `aiosqlite` and SQLAlchemy for non-blocking database operations.

## Project Structure

* `app/main.py`: The FastAPI application entry point.
* `app/models.py`: SQLAlchemy database models (`Author`, `Book`, `Member`, `Loan`).
* `app/schemas.py`: Pydantic models for API request/response validation.
* `app/crud.py`: Database operations (Create, Read, Update, Delete).
* `app/database.py`: Database connection setup.
* `app/routers/`: API route definitions (`books.py`, `authors.py`).
* `seed_db.py`: Script to populate the database with initial dummy data.

## Installation and Setup

1. **Create and activate a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   .\venv\Scripts\Activate.ps1   # On Windows
   source venv/bin/activate      # On Linux/Mac
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Initialize the Database:**
   The database tables will be automatically created on application startup thanks to the `lifespan` event in `main.py`. If you want to populate it with dummy data:
   ```bash
   python seed_db.py
   ```

## Running the Application

To start the API server, use `uvicorn`:

```bash
python -m uvicorn app.main:app --reload
```

The API will be accessible at: [http://localhost:8000](http://localhost:8000)

## API Documentation

FastAPI automatically generates interactive API documentation. Once the server is running, you can access:

* **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
* **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

### Main Endpoints

#### Books (`/books`)
* `GET /books/`: List all books.
* `POST /books/`: Create a new book.
* `GET /books/search?q={query}`: Search books by title or author name.
* `GET /books/overdue`: Get a list of overdue books.
* `GET /books/{book_id}`: Get details of a specific book.
* `POST /books/{book_id}/borrow?member_id={id}`: Borrow a book.
* `POST /books/return/{loan_id}`: Return a borrowed book.

#### Authors (`/authors`)
* `GET /authors/`: List all authors.
* `POST /authors/`: Create a new author.
* `GET /authors/{author_id}`: Get details of a specific author, including their books.