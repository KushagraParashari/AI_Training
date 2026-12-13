from fastapi import HTTPException
from sqlalchemy.orm import Session, selectinload
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from models.employee_model import Employee
from schemas.employee_schema import (EmployeeBase, EmployeeCreate, EmployeeResponse)

#create employee
def create_employee(request: EmployeeCreate, db: Session):
    
        existing_employee = db.query(Employee).filter(Employee.email == request.email).first()
        if existing_employee:
            
            raise HTTPException(status_code=409, detail="employee email exists")

        employee = Employee(
            employee_name= request.employee_name,
            email=request.email,
            salary = request.salary,
            city = request.city
        )

        db.add(employee)
        db.commit()
        db.refresh(employee)
        print("1")
        return employee

def all_employee(db: Session):
      employees = (db.query(Employee).options(selectinload(Employee.departments)).all())
      return employees

def update_employee(db:Session, employee_id: int, employee_data: EmployeeCreate):
      employee = db.query(Employee).filter(Employee.employee_id == employee_id).first()
      if not employee:
            raise HTTPException(status_code=404, detail="Employee not found")
      employee.employee_name = employee_data.employee_name
      employee.email = employee_data.email
      employee.salary = employee_data.salary
      employee.city = employee_data.city
      db.commit()
      db.refresh(employee)
      return employee



def get_employee_by_id(db: Session, employee_id: int):

    employee = db.query(Employee).filter(
        Employee.employee_id == employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee





    




    
    