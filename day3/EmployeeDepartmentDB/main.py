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
        "message":"emplloyee department"
    }

@app.post("/employees", response_model = EmployeeResponse, status_code=201, tags=["Employees"])
def create_employee(request: EmployeeCreate):
    db = SessionLocal()
    
        #call employee service
    
    employee = employee_service.create_employee(request, db)
    response = EmployeeResponse.model_validate(employee)
    
    return response
    
        


