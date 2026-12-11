
from fastapi import FastAPI

app = FastAPI()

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

