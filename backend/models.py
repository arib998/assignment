from sqlalchemy import Column, Integer, String, Float, Date
from database import Base

class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    quantity = Column(Float, nullable=True)
    date = Column(Date, nullable=True)
    order = Column(Integer, nullable=False, default=0)
