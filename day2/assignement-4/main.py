from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from config.database import engine, Base, get_db
from models.ticket_model import SupportTicket
from schemas.ticket_schema import (
    TicketCreate,
    TicketUpdate,
    TicketResponse
)
from services import ticket_service as service

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="IT Support Ticket Management System"
)

@app.post("/tickets", response_model=TicketResponse, status_code=201, tags=["Tickets"])
def create_ticket(ticket: TicketCreate, db: Session = Depends(get_db)):
    return service.create_ticket(db, ticket)

@app.get("/tickets", response_model=list[TicketResponse], tags=["Tickets"] )
def get_all_tickets( db: Session = Depends(get_db) ):
    return service.get_all_tickets(db)

@app.get( "/tickets/high-priority", response_model=list[TicketResponse], tags=["Tickets"] )
def get_high_priority_tickets( db: Session = Depends(get_db) ):
    return service.get_high_priority_tickets(db)

@app.get( "/tickets/{ticket_id}", response_model=TicketResponse, tags=["Tickets"] )
def get_ticket( ticket_id: int, db: Session = Depends(get_db) ):
    ticket = service.get_ticket_by_id(db, ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found" )
    return ticket

@app.put(
    "/tickets/{ticket_id}",
    response_model=TicketResponse,
    tags=["Tickets"]
)
def update_ticket(
    ticket_id: int,
    ticket_data: TicketUpdate,
    db: Session = Depends(get_db)
):
    ticket = service.update_ticket(db, ticket_id, ticket_data )
    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )
    return ticket

@app.delete(
    "/tickets/{ticket_id}",
    tags=["Tickets"]
)
def delete_ticket(
    ticket_id: int,
    db: Session = Depends(get_db)
):
    ticket = service.delete_ticket(db, ticket_id)
    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )
    return {
        "message": "Ticket deleted successfully",
        "ticket_id": ticket_id
    }

@app.get( "/", tags=["Home"] )
def home():
    return {
        "message": "Welcome to IT Support Ticket Management System"
    }

