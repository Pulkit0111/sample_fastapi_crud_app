from fastapi import FastAPI, HTTPException
from models import StudentCreate, Student, StudentUpdate
from database import insert, read, update, delete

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
    student = new_student.model_dump()
    student["id"] = insert(student)
    return student

#R --> Read --> Getting data from the server --> GET -> Reading from the DB
@app.get("/students")
def get_all_students() -> list[Student]:
    students = read()
    return students

@app.get("/students/{student_id}") # -> Reading from the DB
def get_one_student(student_id: int) -> Student:
    students = read(student_id)
    if len(students) == 0:
        raise HTTPException(status_code=404, detail="Student not found")
    return students[0]

#U --> Update (Put/Patch) --> PUT / PATCH -> Writing in the DB
@app.put("/students/{student_id}")
def replace_student(student_id: int, updated: StudentCreate) -> Student:
    students = read(student_id)
    
    if len(students) == 0:
        raise HTTPException(status_code=404, detail="Student not found")
    
    student = students[0]
    new_data = updated.model_dump()
    
    student["name"] = new_data["name"]
    student["age"] = new_data["age"]
    student["course"] = new_data["course"]
    student["is_active"] = new_data["is_active"]
    
    update(student_id, student)
    return student
    

@app.patch("/students/{student_id}")
def update_student(student_id: int, changes: StudentUpdate) -> Student:
    students = read(student_id)
    
    student = students[0]
    
    if len(students) == 0:
        raise HTTPException(status_code=404, detail="Student not found")
    
    new_data = changes.model_dump(exclude_unset=True)
    for key, value in new_data.items():
        student[key] = value
    
    update(student_id, student)
    return student
    
    

#D --> Delete --> DELETE -> Writing in the DB
@app.delete("/students/{student_id}")
def delete_student(student_id: int) -> dict:
    students = read(student_id)
    
    if len(students) == 0:
        raise HTTPException(status_code=404, detail="Student not found")
    
    delete(student_id)
    
    return {
        "message": f"Student with id {student_id} has been deleted!"
    }