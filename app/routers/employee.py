from fastapi import APIRouter
from app.database import SessionLocal
from app.models.employee_nodel import Employee

router = APIRouter(prefix="/employee")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
async def create():
    pass

@router.get("/")
async def read():
    db = get_db()
    return db

@router.put("/")
async def update():
    pass

@router.delete("/")
async def delete():
    pass