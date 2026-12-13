from sqlalchemy import Integer, String, Column , Numeric
from sqlalchemy.orm import relationship
from config.database import Base
from sqlalchemy import Integer, String, ForeignKey, Numeric, CheckConstraint
class Employee(Base):
    __tablename__ = "employees"
    __table_args__ = (
        CheckConstraint(
            "salary > 0",
            name="ck_employee_salary_positive"
        ),
    )

    employee_id = Column(
        Integer,
        primary_key= True,
        autoincrement= True,
        index=True

    )

    employee_name = Column(
        String(100),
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
    department_id= Column(
        Integer,
        ForeignKey("departments.department_id"),
        nullable= False
    )
    status = Column(
        String(20),
        default="active",
        nullable=False
    )

    department = relationship(
        'Department',
        cascade="all, delete-orphan"
    )

    