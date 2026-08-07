from sqlalchemy import func
from sqlalchemy.orm import Session

from app.guia_devolucao.model import (
    GuiaDevolucao,
    StatusGuiaDevolucao,
)

from app.trocas_devolucoes.troca_model import (
    TrocaDevolucao,
    StatusTrocaDevolucao,
)


class DashboardRepository:

    @staticmethod
    def obter_indicadores(
        db: Session,
    ) -> dict:

        return {

            "trocas_pendentes": db.query(func.count(TrocaDevolucao.id))
            .filter(
                TrocaDevolucao.status == StatusTrocaDevolucao.PENDENTE
            )
            .scalar(),

            "trocas_em_guia": db.query(func.count(TrocaDevolucao.id))
            .filter(
                TrocaDevolucao.status == StatusTrocaDevolucao.EM_GUIA
            )
            .scalar(),

            "trocas_finalizadas": db.query(func.count(TrocaDevolucao.id))
            .filter(
                TrocaDevolucao.status == StatusTrocaDevolucao.FINALIZADO
            )
            .scalar(),

            "guias_pendentes": db.query(func.count(GuiaDevolucao.id))
            .filter(
                GuiaDevolucao.status == StatusGuiaDevolucao.PENDENTE
            )
            .scalar(),

            "guias_enviadas": db.query(func.count(GuiaDevolucao.id))
            .filter(
                GuiaDevolucao.status == StatusGuiaDevolucao.ENVIADA
            )
            .scalar(),

            "guias_finalizadas": db.query(func.count(GuiaDevolucao.id))
            .filter(
                GuiaDevolucao.status == StatusGuiaDevolucao.FINALIZADA
            )
            .scalar(),

            "guias_canceladas": db.query(func.count(GuiaDevolucao.id))
            .filter(
                GuiaDevolucao.status == StatusGuiaDevolucao.CANCELADA
            )
            .scalar(),
        }