from fastapi import FastAPI

from app.core.database import Base, engine
from app.produto import model
from app.produto.router import router as produto_router
from app.localizacao.router import router as localizacao_router
from app.produto_localizacao.router import (
    router as produto_localizacao_router,
)

app = FastAPI(
    title="WMS Baradel API",
    version="Build0003",
)

# Registra as rotas
app.include_router(produto_router)
app.include_router(localizacao_router)
app.include_router(produto_localizacao_router)

@app.get("/")
def raiz():
    return {
        "mensagem": "API WMS Baradel online!"
    }