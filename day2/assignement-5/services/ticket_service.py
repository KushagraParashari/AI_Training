from sqlalchemy.orm import Session
from models.ticket_model import EmployeeFeedback
from schemas.ticket_schema import FeedbackCreate, FeedbackUpdate

def create_feedback(db: Session, feedback: FeedbackCreate):
    new_feedback = EmployeeFeedback(
        employee_name=feedback.employee_name,
        department=feedback.department,
        feedback_category=feedback.feedback_category,
        rating=feedback.rating,
        comments=feedback.comments
    )
    db.add(new_feedback)
    db.commit()
    db.refresh(new_feedback)
    return new_feedback

def get_all_feedback(db: Session):
    return db.query(EmployeeFeedback).all()

def get_feedback_by_id(db: Session, feedback_id: int):
    return db.query(EmployeeFeedback).filter(
        EmployeeFeedback.feedback_id == feedback_id
    ).first()

def update_feedback(
    db: Session,
    feedback_id: int,
    feedback_data: FeedbackUpdate
):
    feedback = get_feedback_by_id(db, feedback_id)
    if feedback:
        feedback.rating = feedback_data.rating
        feedback.comments = feedback_data.comments
        db.commit()
        db.refresh(feedback)
    return feedback

def delete_feedback(db: Session, feedback_id: int):

    feedback = get_feedback_by_id(db, feedback_id)
    if feedback:
        db.delete(feedback)
        db.commit()
    return feedback

def get_feedback_by_department(db: Session, department: str):

    return db.query(EmployeeFeedback).filter(
        EmployeeFeedback.department == department
    ).all()

