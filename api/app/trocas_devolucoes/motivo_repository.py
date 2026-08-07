from sqlalchemy.orm import Session

from app.trocas_devolucoes.motivo_model import MotivoDevolucao


class MotivoRepository:

    @staticmethod
    def buscar_por_id(
        db: Session,
        motivo_id: int,
    ) -> MotivoDevolucao | None:

        return (
            db.query(MotivoDevolucao)
            .filter(MotivoDevolucao.id == motivo_id)
            .first()
        )

    @staticmethod
    def buscar_por_descricao(
        db: Session,
        descricao: str,
    ) -> MotivoDevolucao | None:

        return (
            db.query(MotivoDevolucao)
            .filter(MotivoDevolucao.descricao == descricao)
            .first()
        )

    @staticmethod
    def listar(
        db: Session,
    ) -> list[MotivoDevolucao]:

        return (
            db.query(MotivoDevolucao)
            .order_by(MotivoDevolucao.descricao)
            .all()
        )

    @staticmethod
    def listar_ativos(
        db: Session,
    ) -> list[MotivoDevolucao]:

        return (
            db.query(MotivoDevolucao)
            .filter(MotivoDevolucao.ativo.is_(True))
            .order_by(MotivoDevolucao.descricao)
            .all()
        )

    @staticmethod
    def criar(
        db: Session,
        motivo: MotivoDevolucao,
    ) -> MotivoDevolucao:

        db.add(motivo)
        db.commit()
        db.refresh(motivo)

        return motivo

    @staticmethod
    def atualizar(
        db: Session,
        motivo: MotivoDevolucao,
    ) -> MotivoDevolucao:

        db.commit()
        db.refresh(motivo)

        return motivo