from pydantic import BaseModel, Field, ConfigDict
from typing import Literal

class TicketCreate(BaseModel):
    employee_name: str = Field(min_length=2, max_length=100)
    issue_category: str = Field(min_length=2, max_length=100)
    description: str = Field(min_length=5, max_length=100)
    priority: Literal["Low", "Medium", "High"]

class TicketUpdate(BaseModel):

    status: Literal["Open", "In Progress", "Resolved"]

class TicketResponse(BaseModel):
    ticket_id: int
    employee_name: str
    issue_category: str
    description: str
    priority: str
    status: str
    model_config = ConfigDict(from_attributes=True)

