from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
import models
import schemas
import auth as auth_utils

router = APIRouter(prefix="/aprendices", tags=["Gestión de Aprendices"])


@router.get("/", response_model=List[schemas.AprendizOut])
def listar_aprendices(
    db: Session = Depends(get_db),
    usuario_actual: models.Aprendiz = Depends(auth_utils.get_current_user),
):
    return db.query(models.Aprendiz).all()


@router.get("/{aprendiz_id}", response_model=schemas.AprendizOut)
def obtener_aprendiz(
    aprendiz_id: int,
    db: Session = Depends(get_db),
    usuario_actual: models.Aprendiz = Depends(auth_utils.get_current_user),
):
    aprendiz = db.query(models.Aprendiz).filter(models.Aprendiz.id == aprendiz_id).first()
    if not aprendiz:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Aprendiz no encontrado")
    return aprendiz


@router.post("/", response_model=schemas.AprendizOut, status_code=status.HTTP_201_CREATED)
def crear_aprendiz(aprendiz: schemas.AprendizCreate, db: Session = Depends(get_db)):
    existente = db.query(models.Aprendiz).filter(models.Aprendiz.email == aprendiz.email).first()
    if existente:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="El correo ya está registrado")

    nuevo_aprendiz = models.Aprendiz(
        nombre=aprendiz.nombre,
        apellido=aprendiz.apellido,
        documento=aprendiz.documento,
        ficha=aprendiz.ficha,
        email=aprendiz.email,
        hashed_password=auth_utils.get_password_hash(aprendiz.password),
    )
    db.add(nuevo_aprendiz)
    db.commit()
    db.refresh(nuevo_aprendiz)
    return nuevo_aprendiz


@router.put("/{aprendiz_id}", response_model=schemas.AprendizOut)
def actualizar_aprendiz(
    aprendiz_id: int,
    datos: schemas.AprendizBase,
    db: Session = Depends(get_db),
    usuario_actual: models.Aprendiz = Depends(auth_utils.get_current_user),
):
    aprendiz = db.query(models.Aprendiz).filter(models.Aprendiz.id == aprendiz_id).first()
    if not aprendiz:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Aprendiz no encontrado")

    aprendiz.nombre = datos.nombre
    aprendiz.apellido = datos.apellido
    aprendiz.documento = datos.documento
    aprendiz.ficha = datos.ficha
    aprendiz.email = datos.email

    db.commit()
    db.refresh(aprendiz)
    return aprendiz


@router.patch("/{aprendiz_id}", response_model=schemas.AprendizOut)
def actualizar_parcial_aprendiz(
    aprendiz_id: int,
    datos: schemas.AprendizUpdate,
    db: Session = Depends(get_db),
    usuario_actual: models.Aprendiz = Depends(auth_utils.get_current_user),
):
    aprendiz = db.query(models.Aprendiz).filter(models.Aprendiz.id == aprendiz_id).first()
    if not aprendiz:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Aprendiz no encontrado")

    datos_actualizados = datos.model_dump(exclude_unset=True)
    for campo, valor in datos_actualizados.items():
        setattr(aprendiz, campo, valor)

    db.commit()
    db.refresh(aprendiz)
    return aprendiz


@router.delete("/{aprendiz_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_aprendiz(
    aprendiz_id: int,
    db: Session = Depends(get_db),
    usuario_actual: models.Aprendiz = Depends(auth_utils.get_current_user),
):
    aprendiz = db.query(models.Aprendiz).filter(models.Aprendiz.id == aprendiz_id).first()
    if not aprendiz:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Aprendiz no encontrado")

    db.delete(aprendiz)
    db.commit()
    return None
