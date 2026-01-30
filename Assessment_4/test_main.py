from fastapi.testclient import TestClient # type: ignore
from main import app

client = TestClient(app)

# Fixture data
student_data = {
    "id": 1,
    "name": "Arun",
    "age": 22,
    "course": "Python"
}

def test_create_student():
    response = client.post("/students", json=student_data)
    assert response.status_code == 200
    assert response.json()["name"] == "Arun"

def test_create_duplicate_student():
    response = client.post("/students", json=student_data)
    assert response.status_code == 400

def test_get_students():
    response = client.get("/students")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_student_by_id():
    response = client.get("/students/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1

def test_get_invalid_student():
    response = client.get("/students/999")
    assert response.status_code == 404

def test_update_student():
    updated = {
        "id": 1,
        "name": "Arun Kumar",
        "age": 23,
        "course": "FastAPI"
    }
    response = client.put("/students/1", json=updated)
    assert response.status_code == 200
    assert response.json()["name"] == "Arun Kumar"

def test_delete_student():
    response = client.delete("/students/1")
    assert response.status_code == 200

def test_delete_invalid_student():
    response = client.delete("/students/1")
    assert response.status_code == 404
