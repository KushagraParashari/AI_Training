from fastapi import HTTPException
from sqlalchemy.orm import Session, joinedload
from sqlalchemy.exc import SQLAlchemyError, IntegrityError

from models.employee_model import Employee
from models.department_model import Department

from schemas.employee_schema import EmployeeCreate
from config.logger import logger


# VALIDATE DEPARTMENT
def validate_department(department_id: int, db: Session):

    department = (
        db.query(Department)
        .filter(
            Department.department_id == department_id
        )
        .first()
    )

    if not department:
        raise HTTPException(
            status_code=404,
            detail="Department not found"
        )

    return department


# CREATE EMPLOYEE
def create_employee(request: EmployeeCreate, db: Session):

    validate_department(request.department_id, db)

    employee = Employee(
        employee_name=request.employee_name, # type: ignore[assignment]
        status=request.status,
        salary=request.salary,
        city=request.city,
        department_id=request.department_id
    )

    try:
        db.add(employee)
        db.commit()
        db.refresh(employee)

        logger.info(
            f"Employee created successfully: {employee.employee_id}"
        )

        return employee

    except IntegrityError:
        db.rollback()
        logger.exception("Employee creation conflict")

        raise HTTPException(
            status_code=409,
            detail="Employee creation violates database constraints"
        )

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Error creating employee")

        raise HTTPException(
            status_code=500,
            detail="Database error"
        )


# GET ALL EMPLOYEES
def get_all_employees(db: Session):

    employees = db.query(Employee).all()

    return employees


# GET EMPLOYEE BY ID WITH DEPARTMENT DETAILS
def get_employee_by_id(employee_id: int, db: Session):

    employee = (
        db.query(Employee)
        .options(joinedload(Employee.department))
        .filter(
            Employee.employee_id == employee_id
        )
        .first()
    )

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee


# UPDATE EMPLOYEE
def update_employee(
    employee_id: int,
    request: EmployeeCreate,
    db: Session
):

    employee = (
        db.query(Employee)
        .filter(
            Employee.employee_id == employee_id
        )
        .first()
    )

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    validate_department(request.department_id, db)

    employee.employee_name = request.employee_name # type: ignore[assignment]
    employee.status = request.status # type: ignore[assignment]
    employee.salary = request.salary # type: ignore[assignment]
    employee.city = request.city # type: ignore[assignment]
    employee.department_id = request.department_id # type: ignore[assignment]

    try:
        db.commit()
        db.refresh(employee)

        logger.info(
            f"Employee updated successfully: {employee_id}"
        )

        return employee

    except IntegrityError:
        db.rollback()
        logger.exception("Employee update conflict")

        raise HTTPException(
            status_code=409,
            detail="Employee update violates database constraints"
        )

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Error updating employee")

        raise HTTPException(
            status_code=500,
            detail="Database error"
        )


# DELETE EMPLOYEE
def delete_employee(employee_id: int, db: Session):

    employee = get_employee_by_id(
        employee_id,
        db
    )

    try:
        db.delete(employee)
        db.commit()

        logger.info(
            f"Employee deleted successfully: {employee_id}"
        )

        return {
            "message": "Employee deleted successfully"
        }

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Error deleting employee")

        raise HTTPException(
            status_code=500,
            detail="Database error"
        )