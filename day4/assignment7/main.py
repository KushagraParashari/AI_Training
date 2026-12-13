from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from config.database import Base, engine, SessionLocal
from config.logger import logger

from models.department_model import Department
from models.employee_model import Employee

from schemas.department_schema import (
    DepartmentCreate,
    DepartmentResponse
)

from schemas.employee_schema import (
    EmployeeCreate,
    EmployeeResponse,
   
)

from services import (
    department_service,
    employee_service
)


# CREATE DATABASE TABLES
Base.metadata.create_all(bind=engine)


# FASTAPI APPLICATION
app = FastAPI(
    title="Employee Department Management API",
    description="CRUD Operations using FastAPI, SQLAlchemy and MySQL",
    version="1.0.0"
)


# DATABASE SESSION
def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# =====================================
# DEPARTMENT MANAGEMENT
# =====================================


# 1. CREATE DEPARTMENT
@app.post(
    "/departments",
    response_model=DepartmentResponse,
    status_code=201,
    tags=["Departments"]
)
def create_department(
    request: DepartmentCreate,
    db: Session = Depends(get_db)
):

    return department_service.create_department(
        request,
        db
    )


# 2. GET ALL DEPARTMENTS
@app.get(
    "/departments",
    response_model=list[DepartmentResponse],
    tags=["Departments"]
)
def get_all_departments(
    db: Session = Depends(get_db)
):

    return department_service.get_all_departments(db)


# 3. GET DEPARTMENT BY ID WITH EMPLOYEES
@app.get(
    "/departments/{department_id}",
    response_model=DepartmentResponse,
    tags=["Departments"]
)
def get_department_by_id(
    department_id: int,
    db: Session = Depends(get_db)
):

    return department_service.get_department_by_id(
        department_id,
        db
    )


# 4. UPDATE DEPARTMENT
@app.put(
    "/departments/{department_id}",
    response_model=DepartmentResponse,
    tags=["Departments"]
)
def update_department(
    department_id: int,
    request: DepartmentCreate,
    db: Session = Depends(get_db)
):

    return department_service.update_department(
        department_id,
        request,
        db
    )


# 5. DELETE DEPARTMENT
@app.delete(
    "/departments/{department_id}",
    tags=["Departments"]
)
def delete_department(
    department_id: int,
    db: Session = Depends(get_db)
):

    return department_service.delete_department(
        department_id,
        db
    )


# =====================================
# EMPLOYEE MANAGEMENT
# =====================================


# 6. CREATE EMPLOYEE
@app.post(
    "/employees",
    response_model=EmployeeResponse,
    status_code=201,
    tags=["Employees"]
)
def create_employee(
    request: EmployeeCreate,
    db: Session = Depends(get_db)
):

    return employee_service.create_employee(
        request,
        db
    )


# 7. GET ALL EMPLOYEES
@app.get(
    "/employees",
    response_model=list[EmployeeResponse],
    tags=["Employees"]
)
def get_all_employees(
    db: Session = Depends(get_db)
):

    return employee_service.get_all_employees(db)


# 8. GET EMPLOYEE BY ID WITH DEPARTMENT DETAILS
@app.get(
    "/employees/{employee_id}",
    response_model=EmployeeResponse,
    tags=["Employees"]
)
def get_employee_by_id(
    employee_id: int,
    db: Session = Depends(get_db)
):

    return employee_service.get_employee_by_id(
        employee_id,
        db
    )


# 9. UPDATE EMPLOYEE
@app.put(
    "/employees/{employee_id}",
    response_model=EmployeeResponse,
    tags=["Employees"]
)
def update_employee(
    employee_id: int,
    request: EmployeeCreate,
    db: Session = Depends(get_db)
):

    return employee_service.update_employee(
        employee_id,
        request,
        db
    )


# 10. DELETE EMPLOYEE
@app.delete(
    "/employees/{employee_id}",
    tags=["Employees"]
)
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):

    return employee_service.delete_employee(
        employee_id,
        db
    )