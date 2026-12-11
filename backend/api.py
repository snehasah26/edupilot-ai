from pydantic import BaseModel
from fastapi import FastAPI

app = FastAPI()

class Student(BaseModel):
    name: str
    course: str
    year: int
    attendance: float

@app.get("/")
def home():
    return {
        "message": "Welcome to EduPilot AI API!",
        "status": "Running successfully"
    }

@app.get("/student")
def get_student():
    return {
        "name": "Sneha",
        "course": "B.Tech CSE",
        "year": 2,
        "attendance": 80,
        "status": "Eligible"
    }

@app.post("/student")
def create_student(student: Student):
    return {
        "message": "Student data received successfully",
        "student": student
    }