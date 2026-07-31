from sqlalchemy import select
from sqlalchemy.orm import Session

from app.localizacao.model import Localizacao


class LocalizacaoRepository:

    def listar(self, db: Session) -> list[Localizacao]:
        return db.scalars(
            select(Localizacao).order_by(Localizacao.codigo)
        ).all()

    def buscar_por_id(
        self,
        db: Session,
        localizacao_id: int,
    ) -> Localizacao | None:
        return db.get(Localizacao, localizacao_id)

    def buscar_por_codigo(
        self,
        db: Session,
        codigo: str,
    ) -> Localizacao | None:
        return db.scalar(
            select(Localizacao).where(
                Localizacao.codigo == codigo
            )
        )

    def criar(
        self,
        db: Session,
        localizacao: Localizacao,
    ) -> Localizacao:
        db.add(localizacao)
        db.commit()
        db.refresh(localizacao)
        return localizacao

    def atualizar(
        self,
        db: Session,
        localizacao: Localizacao,
    ) -> Localizacao:
        db.commit()
        db.refresh(localizacao)
        return localizacao

    def excluir(
        self,
        db: Session,
        localizacao: Localizacao,
    ) -> None:
        db.delete(localizacao)
        db.commit()

    @staticmethod
    def buscar_por_codigo(
        db: Session,
        codigo: str,
    ):

        return (
            db.query(Localizacao)
            .filter(Localizacao.codigo == codigo)
            .first()
        )