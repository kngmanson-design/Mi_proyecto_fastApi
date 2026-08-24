from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
import models
import schemas
import auth as auth_utils

router = APIRouter(prefix="/compras", tags=["Gestión de Compras"])


@router.post("/", response_model=schemas.CompraOut, status_code=status.HTTP_201_CREATED)
def registrar_compra(
    compra: schemas.CompraCreate,
    db: Session = Depends(get_db),
    usuario_actual: models.Aprendiz = Depends(auth_utils.get_current_user),
):
    nueva_compra = models.Compra(
        producto=compra.producto,
        cantidad=compra.cantidad,
        valor_unitario=compra.valor_unitario,
        aprendiz_id=usuario_actual.id,
    )
    db.add(nueva_compra)
    db.commit()
    db.refresh(nueva_compra)
    return nueva_compra


@router.get("/", response_model=List[schemas.CompraOut])
def listar_mis_compras(
    db: Session = Depends(get_db),
    usuario_actual: models.Aprendiz = Depends(auth_utils.get_current_user),
):
    return (
        db.query(models.Compra)
        .filter(models.Compra.aprendiz_id == usuario_actual.id)
        .all()
    )


@router.get("/{compra_id}", response_model=schemas.CompraOut)
def obtener_compra(
    compra_id: int,
    db: Session = Depends(get_db),
    usuario_actual: models.Aprendiz = Depends(auth_utils.get_current_user),
):
    compra = (
        db.query(models.Compra)
        .filter(models.Compra.id == compra_id, models.Compra.aprendiz_id == usuario_actual.id)
        .first()
    )
    if not compra:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Compra no encontrada")
    return compra
