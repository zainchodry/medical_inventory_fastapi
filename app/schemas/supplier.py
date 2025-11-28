from pydantic import BaseModel

class SupplierBase(BaseModel):
    name: str
    phone: str
    address: str

class SupplierCreate(SupplierBase):
    pass

class SupplierResponse(SupplierBase):
    id: int

    class Config:
        orm_mode = True
