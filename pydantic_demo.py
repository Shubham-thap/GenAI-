from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Student(BaseModel):
    name: str ='Shubham'
    age: Optional[int]=None
    cgpa: float = Field(gt=0,lt=10,default=5, description='A decimal value representing the CGPA of student')

new_student={ 'age': '13'
}
student= Student(**new_student) ##pydantic Object
student_dict = dict (student)
# print(student_dict['age'])
student_json= student.model_dump_json()
print(student_json)