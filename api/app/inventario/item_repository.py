from sqlalchemy.orm import Session

from app.inventario.item_model import InventarioItem

from sqlalchemy import or_

class InventarioItemRepository:

    @staticmethod
    def listar_por_inventario(
        db: Session,
        inventario_id: int,
        status: str | None = None,
        resultado: str | None = None,
        busca: str | None = None,
        pagina: int = 1,
        itens_por_pagina: int = 50,
        ordenar: str = "ordem_contagem",
        ordem: str = "asc",
        somente_divergencia: bool = False,
        ):

        query = (
            db.query(InventarioItem)
            .filter(
                InventarioItem.inventario_id == inventario_id
            )
        )

        if status:

            query = query.filter(
                InventarioItem.status == status
            )

        if resultado:

            query = query.filter(
                InventarioItem.resultado == resultado
            )

        if somente_divergencia:

            query = query.filter(
                InventarioItem.resultado.in_(
                    [
                        "FALTA",
                        "SOBRA",
                    ]
                )
            )

        if busca:

            query = query.filter(

                or_(

                    InventarioItem.produto_sku.ilike(f"%{busca}%"),

                    InventarioItem.descricao_produto.ilike(f"%{busca}%"),

                    InventarioItem.localizacao_codigo.ilike(f"%{busca}%"),

                )

            )

        campos_ordenacao = {
            "ordem_contagem": InventarioItem.ordem_contagem,
            "produto_sku": InventarioItem.produto_sku,
            "descricao_produto": InventarioItem.descricao_produto,
            "localizacao_codigo": InventarioItem.localizacao_codigo,
            "quantidade_esperada": InventarioItem.quantidade_esperada,
            "quantidade_contada": InventarioItem.quantidade_contada,
            "divergencia": InventarioItem.divergencia,
            "resultado": InventarioItem.resultado,
            "status": InventarioItem.status,
        }

        campo = campos_ordenacao.get(
            ordenar,
            InventarioItem.ordem_contagem,
        )

        if ordem.lower() == "desc":

            query = query.order_by(
                campo.desc()
            )

        else:

            query = query.order_by(
                campo.asc()
            )

        total = query.count()

        itens = (
            query
            .offset((pagina - 1) * itens_por_pagina)
            .limit(itens_por_pagina)
            .all()
        )

        return total, itens    

    @staticmethod
    def buscar_por_inventario_e_produto(
        db: Session,
        inventario_id: int,
        produto_localizacao_id: int,
    ):

        return (
            db.query(InventarioItem)
            .filter(
                InventarioItem.inventario_id == inventario_id,
                InventarioItem.produto_localizacao_id == produto_localizacao_id,
            )
            .first()
        )

    @staticmethod
    def dashboard(
        db: Session,
        inventario_id: int,
    ):

        return (
            db.query(InventarioItem)
            .filter(
                InventarioItem.inventario_id == inventario_id
            )
            .all()
        )

    @staticmethod
    def existe_recontagem_pendente(
        db: Session,
        inventario_id: int,
    ):

        return (
            db.query(InventarioItem)
            .filter(
                InventarioItem.inventario_id == inventario_id,
                InventarioItem.status == "RECONTAGEM",
            )
            .first()
            is not None
        )