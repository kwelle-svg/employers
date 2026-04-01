from typing import Annotated

from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.routers import employee
from app.routers.employee import db_dependacy
from app.database import Base, engine
from app.auth import create_access_token, get_current_user, verify_password

app = FastAPI()
app.include_router(employee.router)
Base.metadata.create_all(bind=engine)

@app.get("/")
async def root():
    return {"message": "message"}

@app.get("/user/me")
async def read_users_me(current_user: str = Depends(get_current_user)):
    return {"user": current_user, "message": "message"}

@app.post("/token")
async def login(db: db_dependacy, form_data: OAuth2PasswordRequestForm = Depends()):
    user = employee.get_user(email=form_data.username, db=db)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    
    if not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    
    access_token = create_access_token(data={"sub": user.email})
    return{"access_token": access_token, "token_type": "bearer"}