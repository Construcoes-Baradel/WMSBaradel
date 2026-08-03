from fastapi import FastAPI

from app.core.database import Base, engine
from app.produto import model
from app.produto.router import router as produto_router
from app.localizacao.router import router as localizacao_router
from app.produto_localizacao.router import (
    router as produto_localizacao_router,
)
from app.movimentacao.router import router as movimentacao_router
from app.estoque.router import router as estoque_router
from app.recebimento.router import router as recebimento_router
from app.expedicao.router import router as expedicao_router
from app.transferencia.router import router as transferencia_router
from app.usuario.router import router as usuario_router
from app.auth.router import router as auth_router

app = FastAPI(
    title="WMS Baradel API",
    version="Build0003",
)

app.include_router(produto_router)
app.include_router(localizacao_router)
app.include_router(produto_localizacao_router)
app.include_router(movimentacao_router)
app.include_router(estoque_router)
app.include_router(recebimento_router)
app.include_router(expedicao_router)
app.include_router(transferencia_router)
app.include_router(usuario_router)
app.include_router(auth_router)


@app.get("/")
def raiz():
    return {
        "mensagem": "API WMS Baradel online!"
    }