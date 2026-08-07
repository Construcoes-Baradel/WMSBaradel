from fastapi import FastAPI

from app.core.database import Base, engine

# ===========================
# Models
# ===========================
from app.produto import model
from app.localizacao import model
from app.produto_localizacao import model
from app.movimentacao import model
from app.usuario import model

# BUILD0013
from app.inventario import model
from app.inventario import item_model
from app.inventario import contagem_model

# ===========================
# Routers
# ===========================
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
from app.inventario.router import router as inventario_router
from app.fornecedor.router import router as fornecedor_router
from app.trocas_devolucoes.motivo_router import router as motivo_router
from app.trocas_devolucoes.troca_router import router as troca_router
from app.guia_devolucao.router import router as guia_devolucao_router
from app.dashboard.router import router as dashboard_router

app = FastAPI(
    title="WMS Baradel API",
    version="Build0013",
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
app.include_router(inventario_router)
app.include_router(fornecedor_router)
app.include_router(motivo_router)
app.include_router(troca_router)
app.include_router(guia_devolucao_router)
app.include_router(dashboard_router)


@app.get("/")
def raiz():
    return {
        "mensagem": "API WMS Baradel online!"
    }