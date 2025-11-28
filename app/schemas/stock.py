from pydantic import BaseModel

class StockInSchema(BaseModel):
    medicine_id: int
    quantity: int

class StockOutSchema(BaseModel):
    medicine_id: int
    quantity: int

class StockHistoryResponse(BaseModel):
    id: int
    medicine_id: int
    change_type: str
    quantity: int

    class Config:
        orm_mode = True
