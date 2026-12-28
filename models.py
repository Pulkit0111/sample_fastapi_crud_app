from pydantic import BaseModel

class StudentCreate(BaseModel):
    pass

class Student(StudentCreate):
    id: int
    
class StudentUpdate(BaseModel):
    pass