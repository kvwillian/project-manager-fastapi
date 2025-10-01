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
    ├── auth.py           # Authentication module
    ├── crud.py           # CRUD operations for Projects and Tasks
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

## Authentication

All API endpoints now require authentication using an API key. The API key should be provided in the `Authorization` header as a Bearer token.

**Default API Key:** `your-secret-api-key-here`

You can set a custom API key using the `API_KEY` environment variable:

```sh
export API_KEY="your-custom-api-key"
uvicorn app.main:app --reload
```

### Example API Usage

```bash
# Create a project
curl -X POST "http://localhost:8000/projects/" \
  -H "Authorization: Bearer your-secret-api-key-here" \
  -H "Content-Type: application/json" \
  -d '{"name": "My Project", "description": "A sample project"}'

# Get tasks with pagination
curl -X GET "http://localhost:8000/projects/{project_id}/tasks/?page=1&per_page=5" \
  -H "Authorization: Bearer your-secret-api-key-here"
```

## Pagination

The `GET /projects/{project_id}/tasks/` endpoint now supports pagination with the following query parameters:

- `page` (default: 1): Page number
- `per_page` (default: 10): Number of items per page

### Pagination Response Format

```json
{
  "items": [
    {
      "id": "uuid",
      "title": "Task title",
      "priority": 1,
      "completed": false,
      "due_date": null,
      "project_id": "uuid",
      "created_at": "2024-01-01T00:00:00"
    }
  ],
  "pagination": {
    "page": 1,
    "per_page": 10,
    "total": 25,
    "total_pages": 3,
    "has_next": true,
    "has_prev": false
  }
}
```

---

**Note:**  
- The FastAPI app will automatically create the required tables in the database on startup.
- Make sure the database container is running before starting the FastAPI app.
- All endpoints require authentication with a valid API key.