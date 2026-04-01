from sqlalchemy import Column, Integer, String, Date, Numeric, ForeignKey
from datetime import datetime
from app.database import Base

class Employee(Base):
    __tablename__ = 'employees'

    id = Column(Integer, primary_key=True)
    first_name = Column(String(50))
    last_name = Column(String(50))
    birth_date = Column(Date)
    salary = Column(Numeric(10, 2))
    email = Column(String, unique=True)
    hashed_password = Column(String(255))
    hired = Column(Date, default=datetime.today().strftime('%Y-%m-%d'))
    role_id = Column(ForeignKey("roles.role_id"), default=2)

class Roles(Base):
    __tablename__ = 'roles'

    role_id = Column(Integer, primary_key=True)
    role_name = Column(String(50))