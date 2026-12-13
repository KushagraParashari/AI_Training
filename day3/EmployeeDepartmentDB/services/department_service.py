from fastapi import HTTPException
from sqlalchemy.orm import Session, selectinload
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from schemas.department_schema import (DepartmentBase, DepartmentCreate, DepartmentResponse)
from models.department_model import Department
from services.employee_service import get_employee_by_id
from config.logger import logger

def create_department(db:Session, request: DepartmentCreate ):
    try:
        get_employee_by_id(db, request.employee_id)
        department = Department(
            department_name= request.department_name,
            location = request.location,
            employee_id = request.employee_id)
        db.add(department)
        db.commit()
        db.refresh(department)
        logger.info(f"Department created : {department.department_id}")
        return department
    except IntegrityError:
        db.rollback()
        logger.warning("department data conflict")


def get_all_departments(db:Session):
    
    departments = db.query(Department).all()
    logger.info(f"Department created ")
    return departments

def get_department_by_id(department_id: int, db: Session ):
    department = db.query(Department).filter(Department.department_id == department_id).first()
    logger.info(f"Department created ")
    return department

def get_department_by_employee(employee_id: int, db:Session):
    get_employee_by_id(employee_id, db)
    departments=db.query(Department).filter(Department.employee_id== employee_id)
    logger.info(f"Department created ")
    return departments


def update_department(department_id: int, request: DepartmentCreate, db: Session):
    department = get_department_by_id(department_id, db)
    get_employee_by_id(db, request.employee_id )

    department.department_name = request.department_name
    department.location = request.location
    department.employee_id = request.employee_id
    db.commit()
    db.refresh(department)
    return department
    
    


