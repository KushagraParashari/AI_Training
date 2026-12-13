
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from config.database import Base


class Department(Base):
    __tablename__ = "Departments"

    department_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    department_name = Column(
        String(100),
        nullable=False
    )
    description = Column(
            String(100),
            nullable= True
        )

    status= Column(
        String(20),
        default="active",
        nullable=False
    )


    employees = relationship(
        "Employee",
        back_populates="department"
    )