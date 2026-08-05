from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict




# ==========================================================
# Criação
# ==========================================================

class InventarioCreate(BaseModel):
    descricao: str
    tipo: str = "GERAL"
    observacao: Optional[str] = None


# ==========================================================
# Atualização
# ==========================================================

class InventarioUpdate(BaseModel):
    descricao: Optional[str] = None
    observacao: Optional[str] = None


# ==========================================================
# Resposta
# ==========================================================

class InventarioResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    codigo: str
    descricao: str
    status: str
    tipo: str

    usuario_abertura_id: int
    usuario_fechamento_id: Optional[int]

    data_abertura: datetime
    data_fechamento: Optional[datetime]

    observacao: Optional[str]


# ==========================================================
# CONTAGEM
# ==========================================================

class InventarioContagemRequest(BaseModel):

    produto_localizacao_id: int

    quantidade: int

class InventarioRecontagemRequest(BaseModel):

    produto_localizacao_id: int

    quantidade: int

class InventarioItemResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int

    inventario_id: int

    produto_sku: str

    descricao_produto: str

    localizacao_codigo: str

    quantidade_esperada: int

    quantidade_contada: Optional[int]

    divergencia: Optional[int]

    resultado: Optional[str]

    status: str

    usuario_contagem_id: Optional[int]

    contado_em: Optional[datetime]


from typing import List


class InventarioListaResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    codigo: str
    descricao: str
    status: str
    tipo: str

    data_abertura: datetime
    data_fechamento: Optional[datetime]

class InventarioItemListaResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int

    ordem_contagem: int

    produto_sku: str

    descricao_produto: str

    localizacao_codigo: str

    quantidade_esperada: int

    quantidade_contada: Optional[int]

    divergencia: Optional[int]

    resultado: Optional[str]

    status: str

class InventarioDashboardInfo(BaseModel):
    id: int
    codigo: str
    descricao: str
    status: str
    tipo: str


class InventarioDashboardResumo(BaseModel):
    total_itens: int

    pendentes: int

    recontagem: int

    contados: int

    aprovados: int

    reprovados: int

    ajustados: int


class InventarioDashboardResultado(BaseModel):
    ok: int

    faltas: int

    sobras: int


class InventarioDashboardPercentuais(BaseModel):
    concluido: float

    divergencia: float


class InventarioDashboardResponse(BaseModel):
    inventario: InventarioDashboardInfo

    resumo: InventarioDashboardResumo

    resultado: InventarioDashboardResultado

    percentuais: InventarioDashboardPercentuais

class InventarioAprovacaoRequest(BaseModel):

    produto_localizacao_id: int

    aprovado: bool

    observacao: Optional[str] = None

class InventarioItemPaginaResponse(BaseModel):

    pagina: int

    itens_por_pagina: int

    total: int

    total_paginas: int

    itens: list[InventarioItemListaResponse]