from sqlalchemy.orm import Session

from app.inventario.contagem_model import InventarioContagem


class InventarioContagemRepository:

    @staticmethod
    def criar(
        db: Session,
        inventario_item_id: int,
        usuario_id: int,
        quantidade: int,
        tipo: str,
        origem: str = "WEB",
        observacao: str | None = None,
    ):

        contagem = InventarioContagem(
            inventario_item_id=inventario_item_id,
            usuario_id=usuario_id,
            quantidade=quantidade,
            tipo=tipo,
            origem=origem,
            observacao=observacao,
        )

        db.add(contagem)

        return contagem