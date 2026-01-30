from fastapi import FastAPI, HTTPException # type: ignore
from pydantic import BaseModel # type: ignore
from typing import List

app = FastAPI()

# In-memory database
students = []

class Student(BaseModel):
    id: int
    name: str
    age: int
    course: str

# CREATE
@app.post("/students", response_model=Student)
def create_student(student: Student):
    for s in students:
        if s["id"] == student.id:
            raise HTTPException(status_code=400, detail="Student already exists")
    students.append(student.model_dump())

    return student

# READ ALL
@app.get("/students", response_model=List[Student])
def get_students():
    return students

# READ BY ID
@app.get("/students/{student_id}", response_model=Student)
def get_student(student_id: int):
    for s in students:
        if s["id"] == student_id:
            return s
    raise HTTPException(status_code=404, detail="Student not found")

# UPDATE
@app.put("/students/{student_id}", response_model=Student)
def update_student(student_id: int, student: Student):
    for index, s in enumerate(students):
        if s["id"] == student_id:
            students[index] = student.dict()
            return student
    raise HTTPException(status_code=404, detail="Student not found")

# DELETE
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for s in students:
        if s["id"] == student_id:
            students.remove(s)
            return {"message": "Student deleted"}
    raise HTTPException(status_code=404, detail="Student not found")
