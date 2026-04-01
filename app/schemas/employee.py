from pydantic import BaseModel
from datetime import date


class EmployeeBase(BaseModel):
    id: int
    first_name: str
    last_name: str
    birth_date: date
    salary: float
    email: str
    hashed_password: str 
    hired: date
    role_id: int