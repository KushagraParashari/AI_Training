
from decimal import Decimal
from pydantic import (
    ConfigDict,
    BaseModel,
    Field
)
from schemas.employee_schema import EmployeeResponse

class DepartmentBase(BaseModel):
    department_name: str=Field(
        min_length=2,
        max_length=100
    )

    location : str = Field(
        min_length=2,
        max_length=100
    )

class DepartmentCreate(DepartmentBase):
    pass


class DepartmentResponse(DepartmentBase):
    department_id: int
    employees:list[EmployeeResponse]= Field(
            default_factory=list
        )
    
    model_config= ConfigDict(
        from_attributes=True
    )




