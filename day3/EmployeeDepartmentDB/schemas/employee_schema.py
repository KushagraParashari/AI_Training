from decimal import Decimal
from pydantic import (
    BaseModel,
    Field,
    EmailStr,
    ConfigDict
)

from schemas.department_schema import DepartmentResponse

#common employee property
class EmployeeBase(BaseModel):

    employee_name: str= Field(
        min_length=2,
        max_length=100
    )

    email: str=Field(
        max_length=150
    )

    salary : int=Field(
        gt=0,
        

    )

    city : str= Field(
        min_length=2,
        max_length=100
    )
#create employee request
class EmployeeCreate(EmployeeBase):
    pass

#create employee response
class EmployeeResponse(EmployeeBase):
    employee_id:int

    departments:list[DepartmentResponse]= Field(
        default_factory=list
    )
    model_config = ConfigDict(
        from_attributes=True
    )


