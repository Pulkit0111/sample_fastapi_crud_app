from fastapi import FastAPI
from models import StudentCreate, Student, StudentUpdate

app = FastAPI(title="Student Management System")

# This is just a home endpoint to see if server is running fine.
@app.get("/")
def get_home():
    return {
        "message": "Welcome to the Student Management System API, Go to /docs to try it out."
    }

#c --> Create --> Sending the data ti the server --> POST -> Writing in the dB
@app.post("/students")
def create_student(new_student: StudentCreate) -> Student:
    pass

#R --> Read --> Getting data from the server --> GET -> Reading from the DB
@app.get("/students")
def get_all_students() -> list[Student]:
    pass

@app.get("/students/{student_id}") # -> Reading from the DB
def get_one_student(student_id: int) -> Student:
    pass

#U --> Update (Put/Patch) --> PUT / PATCH -> Writing in the DB
@app.put("/students/{student_id}")
def replace_student(student_id: int, updated: StudentCreate) -> Student:
    pass

@app.patch("/students/{student_id}")
def update_student(student_id: int, changes: StudentUpdate) -> Student:
    pass

#D --> Delete --> DELETE -> Writing in the DB
@app.delete("/students/{student_id}")
def delete_student(student_id: int) -> dict:
    pass