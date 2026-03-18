from fastapi import APIRouter,Path, Depends
from typing import Optional

from models import Student, UpdateStudent, StudentOUT
from database import students

from dependencies import verify_token


router = APIRouter(prefix="/students", tags=["Students"])

@router.get("/")
def index():
    return {"name":"First data"}

@router.get("/get-student/{student_id}")
def get_student(student_id: int = Path(description="The ID of the student you want to view", gt=0)):
    return students[student_id]

@router.get("/get-by-name")
def get_student(name:Optional[str] = None):
    for student_id in students:
        if students[student_id]["name"] == name:
            return students[student_id]
    return {"Data": "Not Found"}

@router.get("/get-by-name/{student_id}")
def get_student(student_id: int,name:Optional[str] = None):
    for student_id in students:
        if students[student_id]["name"] == name:
            return students[student_id]
    return {"Data": "Not Found"}

@router.post("/create-student/{student_id}")
def create_student(student_id: int,student: Student):
    if student_id in students:
        return {"Error": "Student exists"}
    
    students[student_id] = student
    return students[student_id]

@router.put("/update-student/{student_id}")
def update_student(student_id: int, student: UpdateStudent):
    if student_id not in students:
        return {"Error": "Student does not exist"}
    
    if student.name != None:
        students[student_id] = student.name

    if student.age != None:
        students[student_id] = student.age

    if student.year != None:
        students[student_id] = student.year

    students[student_id] = student
    return students[student_id]

@router.delete("/delete-student/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        return {"Error": "Student does not exists"}
    del students[student_id]
    return {"Message": "Student deleted sucessfully"}

#Executing response model
@router.post("/create-student1/{student_id}", response_model=StudentOUT)
def create_student(student_id: int,student: Student):
    if student_id in students:
        return {"Error": "Student exists"}
    
    students[student_id] = student
    return students[student_id]


@router.get("/")
def get_students(user: str = Depends(verify_token)):
    return students