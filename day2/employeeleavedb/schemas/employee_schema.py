from pydantic import BaseModel, Field, ConfigDict
from typing import Literal

class EmployeeLeaveCreate(BaseModel):
    e_name: str
    dep: str
    leave_type: str
    number_of_days: int = Field(ge=1, le=30)
class EmployeeLeaveUpdate(BaseModel):
    status: Literal["Pending", "Approved", "Rejected"]
class EmployeeLeaveResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    leave_id: int
    e_name: str
    dep: str
    leave_type: str
    number_of_days: int
    status: str