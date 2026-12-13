
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from config.database import Base


class Order(Base):
    __tablename__ = "Orders"

    order_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    order_reference = Column(
        String(150),
        nullable=False
    )
    order_amount = Column(
            decimal =2,
            nullable= False,

        )
    payment_method = Column(
        String(100),
        nullable = False
    )

    customer_id = Column(
        Integer,
        ForeignKey("employees.employee_id"),
        nullable=False
    )

    status = Column(
        String(20),
        default = "active"
    )

    customer = relationship(
        "Customer",
        back_populates="orders"
    )

    