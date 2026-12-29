from pydantic import BaseModel, Field

class StudentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    age: int = Field(gt=4, lt=120)
    course: str
    is_active: bool = True

class Student(StudentCreate):
    id: int
    
class StudentUpdate(BaseModel):
    name: str | None =  Field(default=None, min_length=2, max_length=50)
    age: int | None = Field(default=None, gt=0, lt=120)
    course: str | None = None
    is_active: bool | None = None