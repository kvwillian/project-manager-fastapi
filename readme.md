# FastAPI Project & Task Manager

## Technologies Used

- **FastAPI**: Web framework for building APIs with Python 3.7+
- **SQLAlchemy**: ORM for database interactions (async support)
- **PostgreSQL**: Database (via Docker)
- **Pydantic**: Data validation and settings management
- **Docker Compose**: For orchestrating the PostgreSQL database

## Folder Structure

```
.
├── docker-compose.yml
└── app/
    ├── __init__.py
    ├── crud.py          # CRUD operations for Projects and Tasks
    ├── db.py            # Database connection and session management
    ├── main.py          # FastAPI application and endpoints
    ├── models_db.py     # SQLAlchemy models
    ├── schemas.py       # Pydantic schemas
    └── __pycache__/     # Python bytecode cache
```

## How to Run

### 1. Start the PostgreSQL Database

Make sure you have Docker and Docker Compose installed.

Start the database with:

```sh
docker-compose up -d
```

This will start a PostgreSQL 15 container on port **5433**.

### 2. Install Python Dependencies

Create a virtual environment and install dependencies (you may need to create a `requirements.txt`):

```sh
python -m venv venv
source venv/bin/activate
pip install fastapi[all] sqlalchemy[asyncio] asyncpg pydantic
```

### 3. Run the FastAPI Application

From the `app/` directory (or project root), run:

```sh
uvicorn app.main:app --reload
```

The API will be available at [http://localhost:8000](http://localhost:8000).

### 4. API Documentation

Visit [http://localhost:8000/docs](http://localhost:8000/docs) for the interactive Swagger UI.

---

**Note:**  
- The FastAPI app will automatically create the required tables in the database on startup.
- Make sure the database container is running before starting the FastAPI app.