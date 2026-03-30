from sqlalchemy import Column, Integer, String, Date, Numeric
from datetime import datetime
from app.database import Base

class Employee(Base):
    __tablename__ = 'employees'

    id = Column(Integer, primary_key=True)
    first_name = Column(String(50))
    last_name = Column(String(50))
    birth_date = Column(Date)
    salary = Column(Numeric(10, 2))
    # departament_id = Column()
    hired = Column(Date, default=datetime.today().strftime('%Y-%m-%d'))