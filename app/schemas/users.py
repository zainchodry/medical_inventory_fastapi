from pydantic import BaseModel, EmailStr
from typing import Optional


class UserCreate(BaseModel):
    username:str
    email:EmailStr
    password:str
    is_admin:Optional[bool] = False
    is_active:Optional[bool] = True

class UserOut(BaseModel):
    id:int
    username:str
    email:EmailStr
    is_admin:bool
    is_active:bool

    class Config:
        orm_mode = True


class Token(BaseModel):
    access_token: str
    token_type: str
