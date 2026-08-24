from fastapi import FastAPI

import models
from database import engine
from routers import auth, aprendices, compras

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Sistema ADSO - SENA",
    description="API para la gestión de aprendices y compras",
    version="1.0.0",
)

app.include_router(auth.router)
app.include_router(aprendices.router)
app.include_router(compras.router)
