from models import Employee
from db import SessionLocal

db=SessionLocal()

db = SessionLocal()

new_emp = Employee(
    name="Siddhartha",
    email="sid@example.com",
    role="DevOps Engineer"
)

db.add(new_emp)
db.commit()
print(" Employee inserted successfully!")