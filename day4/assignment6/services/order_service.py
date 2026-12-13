from fastapi import HTTPException
from sqlalchemy.orm import Session, selectinload
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from schemas.order_schema import (OrderBase, OrderCreate, OrderResponse)
from models.order_model import Order
from services.customer_service import get_customer_by_id
from config.logger import logger

def create_order(db:Session, request: OrderCreate ):
    try:
        get_customer_by_id(db, request.customer_id)
        order = Order(
            order_reference= request.order_reference, 
            order_amount = request.order_amount,
            customer_id = request.customer_id,
            status = request.status,
            payment_method = request.payment_method
            )
        db.add(order)
        db.commit()
        db.refresh(order)
        logger.info(f"order created : {order.order_id}")
        return order
    except IntegrityError:
        db.rollback()
        logger.warning("order data conflict")


def get_all_orders(db:Session):
    
    orders = db.query(Order).all()
    logger.info(f"order created ")
    return orders

def get_order_by_id(order_id: int, db: Session ):
    order = db.query(Order).filter(Order.order_id == order_id).first()
    logger.info(f"order created ")
    return order

def get_order_by_customer(customer_id: int, db:Session):
    get_customer_by_id(db ,customer_id)
    orders=db.query(Order).filter(Order.customer_id== customer_id)
    logger.info(f"order created ")
    return orders


def update_order(order_id: int, request: OrderCreate, db: Session):
    order = get_order_by_id(order_id, db)
    get_customer_by_id(db, request.customer_id )

    order.order_reference = request.order_reference # type: ignore[assignment]
    order.amount = request.order_amount # type: ignore[assignment]
    order.payment_method = request.payment_method # type: ignore[assignment]
    order.status = request.status # type: ignore[assignment]
    order.customer_id = request.customer_id # type: ignore[assignment]
    db.commit()
    db.refresh(order)
    return order


def delete_order(order_id: int , db: Session):
    order = db.query(Order).filter(order_id == Order.order_id)
    db.delete(order)
    db.commit()
    return {"message": "order delete successful"}




    
    


