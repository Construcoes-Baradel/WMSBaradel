from sqlalchemy.orm import Session

from app.fornecedor.model import Fornecedor


class FornecedorRepository:

    @staticmethod
    def buscar_por_id(
        db: Session,
        fornecedor_id: int,
    ) -> Fornecedor | None:

        return (
            db.query(Fornecedor)
            .filter(Fornecedor.id == fornecedor_id)
            .first()
        )

    @staticmethod
    def buscar_por_nome(
        db: Session,
        nome: str,
    ) -> Fornecedor | None:

        return (
            db.query(Fornecedor)
            .filter(Fornecedor.nome == nome)
            .first()
        )

    @staticmethod
    def listar(
        db: Session,
    ) -> list[Fornecedor]:

        return (
            db.query(Fornecedor)
            .order_by(Fornecedor.nome)
            .all()
        )

    @staticmethod
    def listar_ativos(
        db: Session,
    ) -> list[Fornecedor]:

        return (
            db.query(Fornecedor)
            .filter(Fornecedor.ativo.is_(True))
            .order_by(Fornecedor.nome)
            .all()
        )

    @staticmethod
    def criar(
        db: Session,
        fornecedor: Fornecedor,
    ) -> Fornecedor:

        db.add(fornecedor)
        db.commit()
        db.refresh(fornecedor)

        return fornecedor

    @staticmethod
    def atualizar(
        db: Session,
        fornecedor: Fornecedor,
    ) -> Fornecedor:

        db.commit()
        db.refresh(fornecedor)

        return fornecedor