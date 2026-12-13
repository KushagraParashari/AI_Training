
from decimal import Decimal
from pydantic import (
    ConfigDict,
    BaseModel,
    Field
)
from typing import Literal

class OrderBase(BaseModel):
    order_reference: str=Field(
        min_length=2,
        max_length=150
    )

    order_amount : Decimal = Field(
        gt=0

    )

    payment_method: Literal["Card", "UPI"]
    status : str = Field(
        min_length=2,
        max_length=100
    )

class OrderCreate(OrderBase):
    customer_id: int= Field(gt=0)
    gt=0

class OrderResponse(OrderBase):
    order_id: int
    customer_id: int = Field(gt=0)
    model_config= ConfigDict(
        from_attributes=True
    )




