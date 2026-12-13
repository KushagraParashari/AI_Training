
from decimal import Decimal
from pydantic import (
    ConfigDict,
    BaseModel,
    Field
)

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
    employee_id: int= Field(gt=0)


class DepartmentResponse(DepartmentBase):
    department_id: int
    employee_id: int = Field(gt=0)
    model_config= ConfigDict(
        from_attributes=True
    )




