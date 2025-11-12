from sqlalchemy import Column, Integer, String, DateTime, func
from db import Base


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(120), unique=True, nullable=False)
    role = Column(String(100))
    created_at = Column(DateTime(timezone=True), server_default=func.now())


