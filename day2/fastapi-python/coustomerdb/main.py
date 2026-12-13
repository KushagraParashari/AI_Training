from fastapi import FastAPI, HTTPException
from sqlalchemy.exc import IntegrityError
from config.database import Base, engine, SessionLocal
from models.customer_model import Customer


from schemas.customer_schema import (
    CustomerCreate,
    CustomerUpdate,
    CustomerResponse
)

from services import customer_service as service
app = FastAPI(
    title="coforge Customer Management API",
    version="1.0.0"
    )

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return{"message":"Welcome to the coforge customer management api"}

@app.get("/customers", response_model = list[CustomerResponse])
def GetAllCustomers():
    

    db = SessionLocal()

    try:
        customers= service.GetAllCustomers(db)
       
        return customers

    finally:
        db.close()

@app.get("/customers,{customerId}", response_model=CustomerResponse)
def GetCustomerById(customerId:int):


    