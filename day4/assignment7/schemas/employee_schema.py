from decimal import Decimal
from pydantic import (
    BaseModel,
    Field,
    EmailStr,
    ConfigDict
)
from typing import Literal

#common employee property
class EmployeeBase(BaseModel):

    employee_name: str= Field(
        min_length=2,
        max_length=100
    )

    status: Literal["active", "Inactive"]= "active"

    salary : int=Field(
        gt=0,
        
    )

    city : str= Field(
        min_length=2,
        max_length=100
    )
#create employee request
class EmployeeCreate(EmployeeBase):
    department_id : int = Field(gt=0)

#create employee response
class EmployeeResponse(EmployeeBase):
    employee_id:int

    
    model_config = ConfigDict(
        from_attributes=True
    )


