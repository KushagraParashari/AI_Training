from fastapi import HTTPException
from sqlalchemy.orm import Session, selectinload
from sqlalchemy.exc import SQLAlchemyError, IntegrityError

from models.department_model import Department
from models.employee_model import Employee
from schemas.department_schema import DepartmentCreate
from config.logger import logger


# CREATE DEPARTMENT
def create_department(request: DepartmentCreate, db: Session):

    existing_department = (
        db.query(Department)
        .filter(
            Department.department_name == request.department_name
        )
        .first()
    )

    if existing_department:
        raise HTTPException(
            status_code=409,
            detail="Department name already exists"
        )

    department = Department(
        department_name=request.department_name,
        location=request.location
    )

    try:
        db.add(department)
        db.commit()
        db.refresh(department)

        logger.info(
            f"Department created successfully: {department.department_id}"
        )

        return department

    except IntegrityError:
        db.rollback()
        logger.exception("Department creation conflict")

        raise HTTPException(
            status_code=409,
            detail="Department name already exists"
        )

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Error creating department")

        raise HTTPException(
            status_code=500,
            detail="Database error"
        )


# GET ALL DEPARTMENTS
def get_all_departments(db: Session):

    departments = (
        db.query(Department)
        .options(selectinload(Department.employees))
        .all()
    )

    return departments


# GET DEPARTMENT BY ID WITH EMPLOYEES
def get_department_by_id(department_id: int, db: Session):

    department = (
        db.query(Department)
        .options(selectinload(Department.employees))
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


# UPDATE DEPARTMENT
def update_department(
    department_id: int,
    request: DepartmentCreate,
    db: Session
):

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

    existing_department = (
        db.query(Department)
        .filter(
            Department.department_name == request.department_name,
            Department.department_id != department_id
        )
        .first()
    )

    if existing_department:
        raise HTTPException(
            status_code=409,
            detail="Department name already exists"
        )

    department.department_name = request.department_name # type: ignore[assignment]
    department.location = request.location

    try:
        db.commit()
        db.refresh(department)

        logger.info(
            f"Department updated successfully: {department_id}"
        )

        return department

    except IntegrityError:
        db.rollback()
        logger.exception("Department update conflict")

        raise HTTPException(
            status_code=409,
            detail="Department name already exists"
        )

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Error updating department")

        raise HTTPException(
            status_code=500,
            detail="Database error"
        )


# DELETE DEPARTMENT
def delete_department(department_id: int, db: Session):

    department = get_department_by_id(
        department_id,
        db
    )

    if department.employees:
        raise HTTPException(
            status_code=409,
            detail="Cannot delete department because employees exist"
        )

    try:
        db.delete(department)
        db.commit()

        logger.info(
            f"Department deleted successfully: {department_id}"
        )

        return {
            "message": "Department deleted successfully"
        }

    except IntegrityError:
        db.rollback()
        logger.exception("Department deletion conflict")

        raise HTTPException(
            status_code=409,
            detail="Cannot delete department because employees exist"
        )

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Error deleting department")

        raise HTTPException(
            status_code=500,
            detail="Database error"
        )