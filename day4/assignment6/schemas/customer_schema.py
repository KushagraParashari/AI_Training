from decimal import Decimal
from typing import Literal
from pydantic import (
    BaseModel,
    Field,
    EmailStr,
    ConfigDict
)

from schemas.order_schema import OrderResponse

#common employee property
class CustomerBase(BaseModel):

    customer_name: str= Field(
        min_length=2,
        max_length=100
    )

    description: str=Field(
        max_length=255
    )

    status: Literal["Active", "Inactive"] = "Active"

#create employee request
class CustomerCreate(CustomerBase):
    pass

#create employee response
class CustomerResponse(CustomerBase):
    customer_id:int

    orders:list[OrderResponse]= Field(
        default_factory=list
    )
    model_config = ConfigDict(
        from_attributes=True
    )


