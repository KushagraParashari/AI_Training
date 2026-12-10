from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
 
import models.employee_model
import services.employee_service
 
from config.database import engine, get_db
from schemas.employee_schema import (
    EmployeeLeaveCreate,
    EmployeeLeaveUpdate,
    EmployeeLeaveResponse
)
 
# Create database tables
models.employee_model.Base.metadata.create_all(bind=engine)
 
app = FastAPI(title="Employee Leave Management System")
 
 
# 1. APPLY FOR LEAVE
@app.post("/leaves",response_model=EmployeeLeaveResponse)
def apply_leave(
    leave: EmployeeLeaveCreate,
    db: Session = Depends(get_db)
):
    return services.employee_service.create_leave(db, leave)

@app.get("/leaves",response_model=list[EmployeeLeaveResponse])
def get_leaves(db: Session = Depends(get_db)):
    return services.employee_service.get_all_leaves(db)

@app.get("/leaves/pending",response_model=list[EmployeeLeaveResponse])
def get_pending(db: Session = Depends(get_db)):
 
    return services.employee_service.get_pending_leaves(db)

@app.get("/leaves/{leave_id}",response_model=EmployeeLeaveResponse)
def get_leave(
    leave_id: int,
    db: Session = Depends(get_db)
):
    leave = services.employee_service.get_leave_by_id(db, leave_id)
    if leave is None:
        raise HTTPException(
            status_code=404,
            detail="Leave request not found"
        )
    return leave

@app.put("/leaves/{leave_id}",response_model=EmployeeLeaveResponse)
def update_leave(
    leave_id: int,
    leave_data: EmployeeLeaveUpdate,
    db: Session = Depends(get_db)
):
    leave = services.employee_service.update_leave(db, leave_id, leave_data)
    if leave is None:
        raise HTTPException(
            status_code=404,
            detail="request not found"
        )
    return leave

@app.delete("/leaves/{leave_id}")
def delete_leave(
    leave_id: int,
    db: Session = Depends(get_db)
):
    result = services.employee_service.delete_leave(db, leave_id)
    if not result:
        raise HTTPException(
            status_code=404,
            detail="Leave request not found"
        )
    return {"message": "Leave deleted successful"}