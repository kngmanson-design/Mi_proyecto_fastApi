from typing import Optional
from datetime import datetime

from pydantic import BaseModel, EmailStr, ConfigDict



class AprendizBase(BaseModel):
    nombre: str
    apellido: str
    documento: str
    ficha: str
    email: EmailStr


class AprendizCreate(AprendizBase):
    password: str


class AprendizUpdate(BaseModel):
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    documento: Optional[str] = None
    ficha: Optional[str] = None
    email: Optional[EmailStr] = None
    activo: Optional[bool] = None


class AprendizOut(AprendizBase):
    id: int
    activo: bool

    model_config = ConfigDict(from_attributes=True)



class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: Optional[str] = None



class CompraBase(BaseModel):
    producto: str
    cantidad: int
    valor_unitario: float


class CompraCreate(CompraBase):
    pass


class CompraOut(CompraBase):
    id: int
    fecha: datetime
    aprendiz_id: int

    model_config = ConfigDict(from_attributes=True)
