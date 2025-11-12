from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import SessionLocal
from models import Employee
from schemas import EmployeeCreate, EmployeeResponse

router = APIRouter()

def get_db():
    db = SessionLocal()          
    try:
        yield db                
    finally:
        db.close()              

@router.post("/employee", response_model=EmployeeResponse)
def create_employee(data: EmployeeCreate, db: Session = Depends(get_db)):
    existing = db.query(Employee).filter(Employee.email == data.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already exists")

    new_emp = Employee(name=data.name, email=data.email, role=data.role)
    db.add(new_emp)            
    db.commit()                 # actually write to DB
    db.refresh(new_emp)         # load generated fields (like id, created_at)
    return new_emp

@router.get("/employee",response_model=list[EmployeeResponse])
def get_all_employees(db: Session = Depends(get_db)):
    employees = db.query(Employee).all()
    return employees

@router.get("/employee/{emp_id}", response_model=EmployeeResponse)
def get_employee_by_id(emp_id: int, db: Session = Depends(get_db)):
    employee = db.query(Employee).filter(Employee.id == emp_id).first()
    
    if employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    
    return employee

from schemas import EmployeeUpdate  # make sure this import is at the top

@router.put("/employee/{emp_id}", response_model=EmployeeResponse)
def update_employee(emp_id: int, updated_data: EmployeeUpdate, db: Session = Depends(get_db)):
    employee = db.query(Employee).filter(Employee.id == emp_id).first()

    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    update_dict = updated_data.model_dump(exclude_unset=True)

    for key, value in update_dict.items():
        setattr(employee, key, value)

    db.commit()
    db.refresh(employee)

    return employee

@router.delete("/employee/{emp_id}")
def delete_employee(emp_id: int, db: Session = Depends(get_db)):
    employee = db.query(Employee).filter(Employee.id == emp_id).first()

    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    db.delete(employee)

    db.commit()

    return {"message": f"Employee with ID {emp_id} deleted successfully"}
