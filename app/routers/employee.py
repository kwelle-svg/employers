from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.employee_model import Employee
from app.schemas.employee import EmployeeBase
from app.auth import create_access_token, get_password_hash, verify_password

router = APIRouter(prefix="/employee")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependacy = Annotated[Session, Depends(get_db)]

@router.post("/")
async def create(employee: EmployeeBase, db: db_dependacy):
    hashed_password = get_password_hash(password=employee.hashed_password)
    new_employee = Employee(first_name=employee.first_name,
                            last_name=employee.last_name,
                            birth_date=employee.birth_date,
                            salary=employee.salary,
                            hashed_password=hashed_password,
                            hired=employee.hired)
    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

@router.get("/")
async def read(db: db_dependacy):
    all_employees = db.query(Employee).all()
    return all_employees

# Только залогиненный этот конкретный пользователь
@router.put("/{id}")
async def update(employee: EmployeeBase, db: db_dependacy, id: int):
    employee_to_update = db.query(Employee).filter(id==id).first()
    employee_to_update.first_name=employee.first_name
    employee_to_update.last_name=employee.last_name
    employee_to_update.birth_date=employee.birth_date
    employee_to_update.salary=employee.salary
    employee_to_update.hired=employee.hired
    db.commit()
    db.refresh(employee_to_update)

# Только пользователь с правами доступа ныжными
@router.delete("/{id}")
async def delete(id: int, db: db_dependacy):
    employee_to_delete = db.query(Employee).filter(id==id).first()
    db.delete(employee_to_delete)
    db.commit()

def get_user(email: str, db: db_dependacy):
    return db.query(Employee).filter(email==email).first()
    if username in fake_db:
        user_dict = fake_db[username]
        return user_dict
    return None

@router.post("/token")
async def login(db: db_dependacy, form_data: OAuth2PasswordRequestForm = Depends()):
    user = get_user(email=form_data.username, db=db)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    
    if not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    
    access_token = create_access_token(data={"sub": user.first_name})
    return{"access_token": access_token, "token_type": "bearer"}