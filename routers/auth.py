from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from database import get_db
import models
import schemas
import auth as auth_utils

router = APIRouter(prefix="/auth", tags=["Autenticación"])


@router.post("/registro", response_model=schemas.AprendizOut, status_code=status.HTTP_201_CREATED)
def registro(aprendiz: schemas.AprendizCreate, db: Session = Depends(get_db)):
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


@router.post("/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    aprendiz = auth_utils.authenticate_user(db, form_data.username, form_data.password)
    if not aprendiz:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Correo o contraseña incorrectos",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = auth_utils.create_access_token(data={"sub": aprendiz.email})
    return {"access_token": access_token, "token_type": "bearer"}
