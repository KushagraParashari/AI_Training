from sqlalchemy import Integer, String, Column , Numeric
from sqlalchemy.orm import relationship
from config.database import Base

class Employee(Base):
    __tablename__ = "employees"

    employee_id = Column(
        Integer,
        primary_key= True,
        autoincrement= True
    )

    employee_name = Column(
        String(100),
        nullable=False
    )

    email = Column(
        String(100),
        unique=True,
        nullable=False

    )

    salary = Column(
        Integer,
        nullable=False
    )

    city = Column(
        String(30),
        nullable=False
    )

    departments = relationship(
        'Department',
        cascade="all, delete-orphan"
    )

    