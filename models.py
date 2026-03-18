from typing import Optional
from pydantic import BaseModel

#Request Body
class Student(BaseModel):
    name: str
    age: int
    year: str

class UpdateStudent(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    year: Optional[str] = None

#Response model
class StudentOUT(BaseModel):
    name: str
    age: int


#creating basemodel for jwt auth
class UserLogin(BaseModel):
    username: str
    password: str