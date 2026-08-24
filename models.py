from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Float, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from database import Base


class Aprendiz(Base):
    __tablename__ = "aprendices"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(50), nullable=False)
    apellido = Column(String(50), nullable=False)
    documento = Column(String(20), unique=True, index=True, nullable=False)
    ficha = Column(String(20), nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    activo = Column(Boolean, default=True)

    compras = relationship(
        "Compra", back_populates="aprendiz", cascade="all, delete-orphan"
    )


class Compra(Base):
    __tablename__ = "compras"

    id = Column(Integer, primary_key=True, index=True)
    producto = Column(String(100), nullable=False)
    cantidad = Column(Integer, nullable=False)
    valor_unitario = Column(Float, nullable=False)
    fecha = Column(DateTime(timezone=True), server_default=func.now())
    aprendiz_id = Column(Integer, ForeignKey("aprendices.id"), nullable=False)

    aprendiz = relationship("Aprendiz", back_populates="compras")
