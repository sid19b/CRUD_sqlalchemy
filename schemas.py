from pydantic import BaseModel
from datetime import datetime

class EmployeeCreate(BaseModel):
    name: str
    email: str
    role: str

class EmployeeResponse(EmployeeCreate):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True    # allows returning SQLAlchemy objects directly

class EmployeeUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    role: str | None = None
