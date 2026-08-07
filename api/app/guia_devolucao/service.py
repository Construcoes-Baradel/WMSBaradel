from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.guia_devolucao.model import (
    GuiaDevolucao,
    StatusGuiaDevolucao,
)

from app.trocas_devolucoes.troca_repository import TrocaDevolucaoRepository
from app.trocas_devolucoes.troca_model import StatusTrocaDevolucao

from app.guia_devolucao.repository import GuiaDevolucaoRepository

from app.guia_devolucao.schema import (
    GuiaDevolucaoCreate,
    GuiaDevolucaoUpdate,
)

from app.fornecedor.repository import FornecedorRepository

from app.trocas_devolucoes.troca_repository import (
    TrocaDevolucaoRepository,
)

from app.trocas_devolucoes.troca_model import (
    StatusTrocaDevolucao,
)

from datetime import datetime


class GuiaDevolucaoService:

    @staticmethod
    def criar(
        db: Session,
        dados: GuiaDevolucaoCreate,
    ) -> GuiaDevolucao:

        fornecedor = FornecedorRepository.buscar_por_id(
            db,
            dados.fornecedor_id,
        )

        if not fornecedor:
            raise HTTPException(
                status_code=404,
                detail="Fornecedor não encontrado.",
            )

        guia = GuiaDevolucao(
            fornecedor_id=dados.fornecedor_id,
            observacao=dados.observacao,
            status=StatusGuiaDevolucao.PENDENTE,
            ativo=True,
        )

        guia = GuiaDevolucaoRepository.criar(
            db,
            guia,
        )

        guia.numero = str(guia.id).zfill(6)

        guia = GuiaDevolucaoRepository.atualizar(
            db,
            guia,
        )

        return guia

    @staticmethod
    def listar(
        db: Session,
    ):

        return GuiaDevolucaoRepository.listar(db)

    @staticmethod
    def buscar(
        db: Session,
        guia_id: int,
    ):

        guia = GuiaDevolucaoRepository.buscar_por_id(
            db,
            guia_id,
        )

        if not guia:
            raise HTTPException(
                status_code=404,
                detail="Guia não encontrada.",
            )

        return guia

    @staticmethod
    def atualizar(
        db: Session,
        guia_id: int,
        dados: GuiaDevolucaoUpdate,
    ):

        guia = GuiaDevolucaoRepository.buscar_por_id(
            db,
            guia_id,
        )

        if not guia:
            raise HTTPException(
                status_code=404,
                detail="Guia não encontrada.",
            )

        if guia.status == StatusGuiaDevolucao.FINALIZADA:
            raise HTTPException(
                status_code=400,
                detail="Guia finalizada não pode ser alterada.",
            )

        guia.observacao = dados.observacao
        guia.nf_devolucao = dados.nf_devolucao
        guia.protocolo = dados.protocolo
        guia.arquivo_pdf = dados.arquivo_pdf

        return GuiaDevolucaoRepository.atualizar(
            db,
            guia,
        )

    @staticmethod
    def adicionar_troca(
        db: Session,
        guia_id: int,
        troca_id: int,
    ) -> GuiaDevolucao:

        guia = GuiaDevolucaoRepository.buscar_por_id(
            db,
            guia_id,
        )

        if not guia:
            raise HTTPException(
                status_code=404,
                detail="Guia não encontrada.",
            )

        if guia.status != StatusGuiaDevolucao.PENDENTE:
            raise HTTPException(
                status_code=400,
                detail="Somente guias pendentes podem receber trocas.",
            )

        troca = TrocaDevolucaoRepository.buscar_por_id(
            db,
            troca_id,
        )

        if not troca:
            raise HTTPException(
                status_code=404,
                detail="Troca não encontrada.",
            )

        if troca.guia_id is not None:
            raise HTTPException(
                status_code=400,
                detail="Esta troca já pertence a uma guia.",
            )

        if troca.fornecedor_id != guia.fornecedor_id:
            raise HTTPException(
                status_code=400,
                detail="Fornecedor da troca é diferente do fornecedor da guia.",
            )

        if troca.status != StatusTrocaDevolucao.PENDENTE:
            raise HTTPException(
                status_code=400,
                detail="Somente trocas pendentes podem ser adicionadas à guia.",
            )

        if guia.status != StatusGuiaDevolucao.PENDENTE:
            raise HTTPException(
                status_code=400,
                detail="Somente guias pendentes podem receber trocas.",
            )

        troca.guia_id = guia.id
        troca.status = StatusTrocaDevolucao.EM_GUIA

        TrocaDevolucaoRepository.atualizar(
            db,
            troca,
        )

        return GuiaDevolucaoRepository.buscar_por_id(
            db,
            guia.id,
        )


    @staticmethod
    def enviar(
        db: Session,
        guia_id: int,
    ) -> GuiaDevolucao:

        guia = GuiaDevolucaoRepository.buscar_por_id(
            db,
            guia_id,
        )

        if not guia:
            raise HTTPException(
                status_code=404,
                detail="Guia não encontrada.",
            )

        if guia.status != StatusGuiaDevolucao.PENDENTE:
            raise HTTPException(
                status_code=400,
                detail="A guia já foi enviada.",
            )

        if len(guia.trocas) == 0:
            raise HTTPException(
                status_code=400,
                detail="A guia não possui trocas.",
            )

        guia.status = StatusGuiaDevolucao.ENVIADA
        guia.data_envio = datetime.now()

        return GuiaDevolucaoRepository.atualizar(
            db,
            guia,
        )

    @staticmethod
    def finalizar(
        db: Session,
        guia_id: int,
    ) -> GuiaDevolucao:

        guia = GuiaDevolucaoRepository.buscar_por_id(
            db,
            guia_id,
        )

        if not guia:
            raise HTTPException(
                status_code=404,
                detail="Guia não encontrada.",
            )

        if guia.status != StatusGuiaDevolucao.ENVIADA:
            raise HTTPException(
                status_code=400,
                detail="A guia precisa estar enviada.",
            )

        if not guia.nf_devolucao:
            raise HTTPException(
                status_code=400,
                detail="Informe a NF de devolução.",
            )

        if not guia.protocolo:
            raise HTTPException(
                status_code=400,
                detail="Informe o protocolo.",
            )

        guia.status = StatusGuiaDevolucao.FINALIZADA

        for troca in guia.trocas:

            troca.status = StatusTrocaDevolucao.FINALIZADO

            TrocaDevolucaoRepository.atualizar(
                db,
                troca,
            )

        return GuiaDevolucaoRepository.atualizar(
            db,
            guia,
        )

    @staticmethod
    def cancelar(
        db: Session,
        guia_id: int,
    ) -> GuiaDevolucao:

        guia = GuiaDevolucaoRepository.buscar_por_id(
            db,
            guia_id,
        )

        if not guia:
            raise HTTPException(
                status_code=404,
                detail="Guia não encontrada.",
            )

        if guia.status == StatusGuiaDevolucao.FINALIZADA:
            raise HTTPException(
                status_code=400,
                detail="Não é possível cancelar uma guia finalizada.",
            )

        if guia.status == StatusGuiaDevolucao.CANCELADA:
            raise HTTPException(
                status_code=400,
                detail="Esta guia já está cancelada.",
            )

        guia.status = StatusGuiaDevolucao.CANCELADA

        for troca in guia.trocas:

            troca.guia_id = None
            troca.status = StatusTrocaDevolucao.PENDENTE

            TrocaDevolucaoRepository.atualizar(
                db,
                troca,
            )

        return GuiaDevolucaoRepository.atualizar(
            db,
            guia,
        )

    @staticmethod
    def remover_troca(
        db: Session,
        guia_id: int,
        troca_id: int,
    ) -> GuiaDevolucao:

        guia = GuiaDevolucaoRepository.buscar_por_id(
            db,
            guia_id,
        )

        if not guia:
            raise HTTPException(
                status_code=404,
                detail="Guia não encontrada.",
            )

        if guia.status != StatusGuiaDevolucao.PENDENTE:
            raise HTTPException(
                status_code=400,
                detail="Somente guias pendentes permitem remover trocas.",
            )

        troca = TrocaDevolucaoRepository.buscar_por_id(
            db,
            troca_id,
        )

        if not troca:
            raise HTTPException(
                status_code=404,
                detail="Troca não encontrada.",
            )

        if troca.guia_id != guia.id:
            raise HTTPException(
                status_code=400,
                detail="Esta troca não pertence a esta guia.",
            )

        troca.guia_id = None
        troca.status = StatusTrocaDevolucao.PENDENTE

        TrocaDevolucaoRepository.atualizar(
            db,
            troca,
        )

        return GuiaDevolucaoRepository.buscar_por_id(
            db,
            guia.id,
        )

    @staticmethod
    def listar_disponiveis(
        db: Session,
        fornecedor_id: int,
    ):

        return TrocaDevolucaoRepository.listar_disponiveis(
            db=db,
            fornecedor_id=fornecedor_id,
        )