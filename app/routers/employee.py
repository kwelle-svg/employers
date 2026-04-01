from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.employee_model import Employee, Roles
from app.schemas.employee import EmployeeBase
from app.auth import get_current_user, get_password_hash

router = APIRouter(prefix="/employee")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependacy = Annotated[Session, Depends(get_db)]

class RoleChecker:
    def __init__(self, allowed_roles: list[str]):
        self.allowed_roles = allowed_roles

    def __call__(self, user: Employee = Depends(get_current_user), db: Session = Depends(get_db)):
        role_id = get_user(user, db).role_id
        if get_current_role(role_id=role_id, db=db).role_name not in self.allowed_roles:
            raise HTTPException(status_code=403, detail="Access denied")
        return user

allow_moderator = RoleChecker(["admin"]) # ПОМЕНЯТЬ НА НОРМАЛЬНЫЙ ОБРАБОТЧИК МЕЖДУ ROLES И АЙДИ


@router.post("/create")
async def create(employee: EmployeeBase, db: db_dependacy, user: Employee = Depends(allow_moderator)):
    hashed_password = get_password_hash(password=employee.hashed_password)
    try:
        new_employee = Employee(first_name=employee.first_name,
                                last_name=employee.last_name,
                                birth_date=employee.birth_date,
                                salary=employee.salary,
                                hashed_password=hashed_password,
                                email=employee.email,
                                hired=employee.hired,
                                role_id=employee.role_id)
        db.add(new_employee)
        db.commit()
        db.refresh(new_employee)
    except:
        raise HTTPException(status_code=400, detail="Can't make")

@router.get("/all")
async def read(db: db_dependacy):
    all_employees = db.query(Employee).all()
    return all_employees

@router.put("/update/{id}")
async def update(employee: EmployeeBase, db: db_dependacy, id: int, user: Employee = Depends(allow_moderator)):
    employee_to_update = db.query(Employee).filter(Employee.id==id).first()
    employee_to_update.first_name=employee.first_name
    employee_to_update.last_name=employee.last_name
    employee_to_update.birth_date=employee.birth_date
    employee_to_update.salary=employee.salary
    employee_to_update.hired=employee.hired
    db.commit()
    db.refresh(employee_to_update)

@router.delete("/del/{id}")
async def delete(id: int, db: db_dependacy, user: Employee = Depends(allow_moderator)):
    employee_to_delete = db.query(Employee).filter(Employee.id==id).first()
    db.delete(employee_to_delete)
    db.commit()

def get_user(email: str, db: Session):
    query = select(Employee).where(Employee.email==email)
    result = db.execute(query)
    return result.scalar_one_or_none()

def get_current_role(role_id: int, db: Session):
    query = select(Roles).where(Roles.role_id==role_id)
    result = db.execute(query)
    return result.scalar_one_or_none()