from sqlalchemy from (
    Column, String, Float , Date, ForeignKey , UniqueConstraint
)

from config.database import base

class Salary(base):
    __tablename__ = "salaries"

    __table_args__ = (
        UniqueConstraint(
            "employee_id",
            "salary_date",
            name"uq_employee_salary_date
        ),
    )

    salary_id = Column(
        String(10),
        primary_key = True
    )

    employee_id = Column(
        String(10),
        ForeignKey("employees.employee_id"),
        nullable=False
    )

    basic_salary = Column(Float, nullable =False)

    bonus = Column(
        Float , nullable=False
    )

    deduction = Column(
        Float , nullable=False
    )

    salary_date = Column(
        
    )

