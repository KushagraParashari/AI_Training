from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from config.database import SessionLocal
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from config.database import Base , engine, get_db
from schemas.customer_schema import (CustomerCreate, CustomerResponse, CustomerBase)
from schemas.order_schema import (OrderBase , OrderCreate, OrderResponse)
from services import (customer_service, order_service)

#create database tables

Base.metadata.create_all(bind=engine)

#crete fastapi application
app=FastAPI(
    title="Customer Order API",
    description="fastapi with mySQL",
    version="1.0.0"
    )

#create endpoint
@app.get("/", tags=["application"])
def home():
    return {
        "message":"Customer Order"
    }

@app.post("/Customers", response_model = CustomerResponse, status_code=201, tags=["Customers"])
def create_Customer(request: CustomerCreate):
    db = SessionLocal()
    
        #call Customer service
    
    Customer = customer_service.create_customer(request, db)
    print("2")
    response = CustomerResponse.model_validate(Customer)
    print("3")
    return response

@app.get("/customers", response_model = list[CustomerResponse], tags=["Customets"])
def get_all_customers():
    db = Depends(get_db)
    customers = customer_service.all_customer(db)
    return customers

@app.put("/customer/{customer_id}", response_model = CustomerResponse, tags=["Customers"])
def update_customer(customer_id: int, request: CustomerCreate):
    db = Depends(get_db)
    customer = customer_service.update_customer(db, customer_id, request)
    return customer

@app.delete("/customer/{customer_id}", tags=["Customers"])
def delete_customer(customer_id: int, db: Session = Depends(get_db)):
    return customer_service.delete_customer(db, customer_id)





@app.post("/Orders", response_model=OrderResponse, status_code=201, tags=["Order"])
def create_Order(request: OrderCreate):
    db= SessionLocal()
    try:
        Order = order_service.create_order(db, request)
        return OrderResponse.model_validate(Order)
    finally:
        db.close()


    

@app.get("/Orders", response_model=list[OrderResponse], tags=["Orders"])
def get_all_Orders():
    db=SessionLocal()
    try:
        Orders= order_service.get_all_orders(db)
        return [
            OrderResponse.model_validate(Order)
            for Order in Orders
        ]

    finally:
        db.close()

@app.get("/Orders/{Order_id}", response_model=OrderResponse, tags=["Order"])
def get_Order_by_id(Order_id: int):
    db = SessionLocal()
    try:
        return order_service.get_order_by_id( Order_id, db)
    finally:
        db.close()

@app.get(
    "/Customers/{Customer_id}/Orders",
    response_model=list[OrderResponse],
    tags=["Order"]
)
def get_Order_by_Customer(Customer_id: int):

    db = SessionLocal()

    try:
        return order_service.get_order_by_customer(
            Customer_id, db
        )

    finally:
        db.close()

@app.put(
    "/Orders/{Order_id}",
    response_model=OrderResponse,
    tags=["Order"]
)
def update_Order(
    Order_id: int,
    request: OrderCreate
):

    db = SessionLocal()

    try:
        return order_service.update_order(
            Order_id, request, db
        )

    finally:
        db.close()


        