from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column
from config.database import Base


class EmployeeFeedback(Base):

    __tablename__ = "employee_feedback"

    feedback_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )

    employee_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    department: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    feedback_category: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    rating: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    comments: Mapped[str] = mapped_column(
        String(500),
        nullable=False
    )