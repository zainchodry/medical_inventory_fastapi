from pydantic import BaseModel
from datetime import date
from typing import Optional

class PurchaseBase(BaseModel):
    supplier_id: int
    category_id: int
    product_name: str
    quantity: int
    unit_price: float
    purchase_date: date

class PurchaseCreate(PurchaseBase):
    pass

class PurchaseResponse(PurchaseBase):
    id: int

    class Config:
        orm_mode = True
