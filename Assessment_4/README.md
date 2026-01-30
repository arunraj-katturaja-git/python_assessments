# Week 4 Python Assessment

## Project Overview
This project is a **Student Management REST API** built using **FastAPI** with **unit testing using Pytest**. It demonstrates core backend development skills including RESTful API design, request validation, CRUD operations, and automated testing.

---

## Tech Stack
- Python 3.12
- FastAPI
- Uvicorn
- Pytest
- HTTPX (for testing)

---

## Features
- Create, Read, Update, Delete (CRUD) APIs
- Request validation using **Pydantic models**
- In-memory data storage (for simplicity)
- Interactive API documentation (Swagger UI)
- Automated unit tests with Pytest

---

## Project Structure
```
Week 4 Python Assessment/
│
├── main.py          # FastAPI application
├── test_main.py    # Pytest unit tests
├── env/             # Virtual environment
└── README.md        # Project documentation
```

---

## Setup Instructions

### 1. Create & Activate Virtual Environment
```bash
python -m venv env
env\Scripts\activate
```

### 2. Install Dependencies
```bash
pip install fastapi uvicorn pytest httpx
```

---

## Running the Application

Start the FastAPI server using Uvicorn:
```bash
uvicorn main:app --reload
```

Access the API:
- Base URL: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs

---

## API Endpoints

| Method | Endpoint | Description |
|------|---------|------------|
| POST | /students | Create a new student |
| GET | /students | Get all students |
| GET | /students/{id} | Get student by ID |
| PUT | /students/{id} | Update student |
| DELETE | /students/{id} | Delete student |

---

## Sample Request (POST /students)
```json
{
  "id": 1,
  "name": "Arunraj",
  "age": 25,
  "course": "Python"
}
```

---

## Running Unit Tests

Run the test suite using Pytest:
``` 
pytest
```

### Test Coverage
- CRUD operations
- Valid and invalid requests
- Duplicate entry handling
- Error scenarios

Total Tests: **8**

---

## Conclusion
This project demonstrates fundamental backend development skills using Python, FastAPI, and Pytest, including API design, validation, testing, and debugging.