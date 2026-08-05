from sqlalchemy.orm import Session

from app.inventario.model import Inventario

from app.inventario.item_model import InventarioItem


class InventarioRepository:

    @staticmethod
    def listar(
        db: Session,
    ):

        return (
            db.query(Inventario)
            .order_by(
                Inventario.id.desc()
            )
            .all()
        )

    @staticmethod
    def buscar_por_id(
        db: Session,
        inventario_id: int,
    ):

        return (
            db.query(Inventario)
            .filter(
                Inventario.id == inventario_id
            )
            .first()
        )

    @staticmethod
    def dashboard(
        db: Session,
        inventario_id: int,
    ):

        itens = (
            db.query(InventarioItem)
            .filter(
                InventarioItem.inventario_id == inventario_id
            )
            .all()
        )

        return itens