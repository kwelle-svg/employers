from typing import Annotated

from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.routers import employee
from app.database import Base, engine
from app.auth import get_current_user, get_password_hash, verify_password, create_access_token

app = FastAPI()
app.include_router(employee.router)
Base.metadata.create_all(bind=engine)

fake_db = {}
db_dependacy = Annotated[Session, Depends(employee.get_db)]

@app.get("/")
async def root():
    return {"message": "message"}

@app.get("/user/me")
async def read_users_me(current_user: str = Depends(get_current_user)):
    return {"user": current_user, "message": "message"}