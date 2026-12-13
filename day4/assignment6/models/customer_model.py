from sqlalchemy import Integer, String, Column , Numeric
from sqlalchemy.orm import relationship
from config.database import Base

class Customer(Base):
    __tablename__ = "customers"

    customer_id = Column(
        Integer,
        primary_key= True,
        autoincrement= True
    )

    customer_name = Column(
        String(100),
        nullable=False,
        unique=True
    )

    description = Column(
        String(100),

    )

    status = Column(
        String(20),
        nullable=False,
        default = "active"
    )

    orders = relationship(
        'Order',
        cascade="all, delete-orphan"
    )

    