from sqlalchemy import Column, Integer, String
from config.database import Base
from sqlalchemy.orm import Mapped, mapped_column

class EmployeeLeave(Base):
    __tablename__="employee_leaves"
    leave_id=Column(Integer, primary_key=True, index=True)
    e_name=Column(String(100), nullable=False)
    dep=Column(String(100), nullable=False)
    leave_type =Column(String(50), nullable=False)
    number_of_days=Column(Integer, nullable=False)
    status:Mapped[str]=mapped_column(
        String(50),
        default="Pending"
    )


