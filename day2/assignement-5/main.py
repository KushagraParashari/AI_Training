from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models.ticket_model
import schemas.ticket_schema
import services.ticket_service
from config.database import engine, Base, get_db

Base.metadata.create_all(bind=engine)
app = FastAPI(
    title="Employee Feedback Management System"
)

@app.post("/feedback", response_model=schemas.FeedbackResponse)
def create_feedback(
    feedback: schemas.ticket_schema.FeedbackCreate,
    db: Session = Depends(get_db)
):
    return services.ticket_service.create_feedback(db, feedback)

@app.get("/feedback", response_model=list[schemas.FeedbackResponse])
def get_all_feedback(db: Session = Depends(get_db)):
    return services.ticket_service.get_all_feedback(db)

@app.get( "/feedback/department/{department}", response_model=list[schemas.FeedbackResponse])
def get_feedback_by_department( department: str, db: Session = Depends(get_db) ):
    return services.ticket_service.get_feedback_by_department(db, department)

@app.get( "/feedback/{feedback_id}", response_model=schemas.ticket_schema.FeedbackResponse )
def get_feedback( feedback_id: int, db: Session = Depends(get_db) ):
    feedback = services.ticket_service.get_feedback_by_id(db, feedback_id)
    if feedback is None:
        raise HTTPException(
            status_code=404,
            detail="Feedback not found"
        )
    return feedback

@app.put( "/feedback/{feedback_id}", response_model=schemas.ticket_schema.FeedbackResponse )
def update_feedback(
    feedback_id: int,
    feedback_data: schemas.ticket_schema.FeedbackUpdate,
    db: Session = Depends(get_db)
):
    feedback = services.ticket_service.update_feedback(
        db,
        feedback_id,
        feedback_data
    )
    if feedback is None:
        raise HTTPException(
            status_code=404,
            detail="Feedback not found"
        )
    return feedback

@app.delete("/feedback/{feedback_id}")
def delete_feedback(
    feedback_id: int,
    db: Session = Depends(get_db)
):
    feedback = services.ticket_service.delete_feedback(db, feedback_id)
    if feedback is None:
        raise HTTPException(
            status_code=404,
            detail="Feedback not found"
        )
    return {
        "message": "Feedback deleted successfully",
        "feedback_id": feedback_id
    }

@app.get("/")
def home():
    return {
        "message": "Welcome to Employee Feedback Management System"
    }


