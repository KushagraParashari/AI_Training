from sqlalchemy import Column, String, Integer, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from config.database import Base

class Department(Base):
    __tablename__="Departments"

    department_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )
    department_name = Column(
        String(100),
        unique=True,
        nullable=False
    )

    location = Column(
        String(100),
        nullable= False
    )
    employee_id = Column(
        Integer,
        ForeignKey("employee.employee_id"),
        nullable=False
    )

    employee = relationship(
        "employee",
        back_populates="departments"
    )
