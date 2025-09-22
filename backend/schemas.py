from pydantic import BaseModel
from typing import Optional
from datetime import date

class ItemBase(BaseModel):
    name: str
    quantity: Optional[float] = None
    date: Optional[date] = None

class ItemCreate(ItemBase):
    pass

class ItemUpdate(ItemBase):
    name: Optional[str] = None
    quantity: Optional[float] = None
    date: Optional[date] = None

class ItemOut(ItemBase):
    id: int
    order: int

    class Config:
        orm_mode = True
