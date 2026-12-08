from pydantic import BaseModel


class ItemCreate(BaseModel):
    description: str
    name: str
    price: float


class ItemResponse(BaseModel):
    id: int
    description: str
    name: str
    price: float


class ItemUpdate(BaseModel):
    description: str
    name: str
    price: float
