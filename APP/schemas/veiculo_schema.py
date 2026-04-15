from pydantic import BaseModel, Field
from typing import Optional
from bson import ObjectId

class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("ObjectId inválido")
        return ObjectId(v)

class VeiculoCreate(BaseModel):
    marca: str
    modelo: str
    ano: int
    preco: float

class Veiculo(BaseModel):
    id: Optional[PyObjectId] = Field(alias="_id")
    marca: str
    modelo: str
    ano: int
    preco: float

    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

class VeiculoUpdate(BaseModel):
    marca: Optional[str] = None
    modelo: Optional[str] = None
    ano: Optional[int] = None
    preco: Optional[float] = None