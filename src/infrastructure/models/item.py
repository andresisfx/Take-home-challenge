from sqlalchemy import Column, Float, Integer, String

from src.infrastructure.database import Base


class ItemModel(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key= True, autoincrement= True)
    name = Column( String, nullable= False)
    description = Column(String)
    price = Column(Float, nullable= False)
