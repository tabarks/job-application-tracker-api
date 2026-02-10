# Job Application Tracker API

A production-style REST API for tracking job applications.  
This project was built to practice real-world backend concepts such as clean API design, database-backed CRUD operations, filtering, and pagination.

The API is implemented using **FastAPI**, **SQLAlchemy**, and **PostgreSQL**, and exposes interactive documentation via Swagger and ReDoc.

---

## Features

- Full CRUD operations for job applications
- Dynamic filtering via query parameters:
  - company
  - status
  - role title
  - application date
- Offset/limit-based pagination for scalable listing endpoints
- SQLAlchemy ORM with PostgreSQL
- Environment-based configuration using `.env`
- Interactive API documentation (Swagger UI & ReDoc)

---

## Tech Stack

- **Python 3.10+**
- **FastAPI**
- **SQLAlchemy**
- **PostgreSQL**
- **Pydantic**
- **Uvicorn**

---

## Running the project

### 1. Create and activate a virtual environment:
 	.```bash.
	.python -m venv .venv
   	.source .venv/bin/activate
   
### 2. Install dependencies:
  	pip install -r requirements.txt

### 3. Configure environment variables:
	Create a .env file in the project root:
	DATABASE_URL=postgresql://user:password@localhost:5432/dbname

### 4. Start the server:
	python -m uvicorn app.main:app --reload
	
The API will be available at:
http://127.0.0.1:8000

## API Documentation
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc# job-application-tracker-api
# job-application-tracker-api
