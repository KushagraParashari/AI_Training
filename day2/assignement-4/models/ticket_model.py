from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from config.database import Base


class SupportTicket(Base):
    __tablename__ = "support_ticket"

    ticket_id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    employee_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    issue_category: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    description: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    priority: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="Open"
    )