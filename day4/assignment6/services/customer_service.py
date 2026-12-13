from fastapi import HTTPException
from sqlalchemy.orm import Session, selectinload
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from models.customer_model import Customer
from schemas.customer_schema import (CustomerBase, CustomerCreate, CustomerResponse)

#create employee
def create_customer(request: CustomerCreate, db: Session):
    
        existing_customer = db.query(Customer).filter(Customer.customer_name == request.customer_name).first()
        if existing_customer:
            
            raise HTTPException(status_code=409, detail="employee email exists")

        customer = Customer(
            customer_name= request.customer_name,
            descripation=request.description,
            status = request.status
        )

        db.add(customer)
        db.commit()
        db.refresh(customer)
        print("1")
        return customer

def all_customer(db: Session):
      customers = (db.query(Customer).options(selectinload(Customer.orders)).all())
      return customers

def update_customer(db:Session, customer_id: int, customer_data: CustomerCreate):
      customer = db.query(Customer).filter(Customer.customer_id == customer_id).first()
      if not customer:
            raise HTTPException(status_code=404, detail="Employee not found")
      customer.customer_name = customer_data.customer_name # type: ignore[assignment]
      customer.description = customer_data.description # type: ignore[assignment]
      customer.status = customer_data.status # type: ignore[assignment]
      db.commit()
      db.refresh(customer)
      return customer



def get_customer_by_id(db: Session, customer_id: int):

    customer = db.query(Customer).options(selectinload(Customer.orders)).filter(
        Customer.customer_id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer

def delete_customer(db:Session, customer_id: int):
     customer = db.query(Customer).filter(Customer.customer_id == customer_id).first()
     if not customer:
          raise HTTPException(
               status_code = 404,
               detail="customer not found"
          )
     db.delete(customer)
     db.commit()
     return {"message": "customer delete successful"}








    




    
    