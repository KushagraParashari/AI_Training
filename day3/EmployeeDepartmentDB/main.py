from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from config.database import SessionLocal
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from config.database import Base , engine, get_db
from schemas.employee_schema import (EmployeeCreate, EmployeeResponse, EmployeeBase)
from schemas.department_schema import (DepartmentBase , DepartmentCreate, DepartmentResponse)
from services import (employee_service, department_service)

#create database tables

Base.metadata.create_all(bind=engine)

#crete fastapi application
app=FastAPI(
    title="employee department API",
    description="fastapi with mySQL",
    version="1.0.0"
    )

#create endpoint
@app.get("/", tags=["application"])
def home():
    return {
        "message":"employee department"
    }

@app.post("/employees", response_model = EmployeeResponse, status_code=201, tags=["Employees"])
def create_employee(request: EmployeeCreate):
    db = SessionLocal()
    
        #call employee service
    
    employee = employee_service.create_employee(request, db)
    print("2")
    response = EmployeeResponse.model_validate(employee)
    print("3")
    return response


@app.get(
    "/employees/{employee_id}",
    response_model=EmployeeResponse,
    tags=["Employees"]
)
def get_employee_by_id(employee_id: int):

    db = SessionLocal()

    try:
        employee = employee_service.get_employee_by_id(
            db,
            employee_id
        )

        return employee

    finally:
        db.close()

@app.post("/departments", response_model=DepartmentResponse, status_code=201, tags=["Department"])
def create_department(request: DepartmentCreate):
    db= SessionLocal()
    try:
        department = department_service.create_department(db, request)
        return DepartmentResponse.model_validate(department)
    finally:
        db.close()


    

@app.get("/departments", response_model=list[DepartmentResponse], tags=["Departments"])
def get_all_departments():
    db=SessionLocal()
    try:
        departments= department_service.get_all_departments(db)
        return [
            DepartmentResponse.model_validate(department)
            for department in departments
        ]

    finally:
        db.close()

@app.get("/departments/{department_id}", response_model=DepartmentResponse, tags=["Department"])
def get_department_by_id(department_id: int):
    db = SessionLocal()
    try:
        return department_service.get_department_by_id( department_id, db)
    finally:
        db.close()

@app.get(
    "/employees/{employee_id}/departments",
    response_model=list[DepartmentResponse],
    tags=["Department"]
)
def get_department_by_employee(employee_id: int):

    db = SessionLocal()

    try:
        return department_service.get_department_by_employee(
            employee_id, db
        )

    finally:
        db.close()

@app.put(
    "/departments/{department_id}",
    response_model=DepartmentResponse,
    tags=["Department"]
)
def update_department(
    department_id: int,
    request: DepartmentCreate
):

    db = SessionLocal()

    try:
        return department_service.update_department(
            department_id, request, db
        )

    finally:
        db.close()