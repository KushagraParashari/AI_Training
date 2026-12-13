from sqlalchemy.orm import Session
from models.employee_model import EmployeeLeave
from schemas.employee_schema import EmployeeLeaveCreate, EmployeeLeaveUpdate
 
 
# CREATE
def create_leave(db: Session, leave: EmployeeLeaveCreate):
    new_leave = EmployeeLeave(
        employee_name=leave.e_name,
        department=leave.dep,
        leave_type=leave.leave_type,
        number_of_days=leave.number_of_days,
        approval_status="Pending"
    )
    db.add(new_leave)
    db.commit()
    db.refresh(new_leave)
    return new_leave

def get_all_leaves(db: Session):
    return db.query(EmployeeLeave).all()

def get_leave_by_id(db: Session, leave_id: int):
    return db.query(EmployeeLeave).filter(
        EmployeeLeave.leave_id==leave_id
    ).first()

def update_leave(
    db:Session,
    leave_id:int,
    leave_data:EmployeeLeaveUpdate
):
    leave = get_leave_by_id(db, leave_id)
    if leave is None:
        return None
    leave.status = leave_data.status
    db.commit()
    db.refresh(leave)
    return leave

def delete_leave(db: Session, leave_id: int):
    leave=get_leave_by_id(db, leave_id)
    if leave is None:
        return False
    db.delete(leave)
    db.commit()
    return True

def get_pending_leaves(db: Session):
    return db.query(EmployeeLeave).filter(
        EmployeeLeave.status=="Pending"
    ).all()


