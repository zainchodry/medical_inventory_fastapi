from pydantic import BaseModel
from datetime import date

class MedicineCreate(BaseModel):
    name: str
    category_id: int
    supplier_id: int
    price: float
    quantity: int
    expiry_date: date

class MedicineResponse(MedicineCreate):
    id: int
    class Config:
        orm_mode = True
