from sqlalchemy.orm import Session, joinedload

from app.inventario.contagem_repository import InventarioContagemRepository

from app.inventario.model import Inventario

from app.inventario.schema import (
    InventarioCreate,
    InventarioUpdate,
    InventarioResponse,
    InventarioContagemRequest,
    InventarioRecontagemRequest,
    InventarioItemResponse,
    InventarioListaResponse,
    InventarioItemListaResponse,
    InventarioAprovacaoRequest,
    InventarioItemPaginaResponse,
    InventarioDashboardInfo,
    InventarioDashboardResumo,
    InventarioDashboardResultado,
    InventarioDashboardPercentuais,
    InventarioDashboardResponse,
)

from app.produto_localizacao.model import ProdutoLocalizacao
from app.inventario.item_model import InventarioItem

from datetime import datetime

from app.inventario.contagem_model import InventarioContagem

from app.movimentacao.model import MovimentacaoEstoque

from fastapi import HTTPException, status

from app.inventario.repository import InventarioRepository
from app.inventario.item_repository import InventarioItemRepository

from app.produto_localizacao.repository import ProdutoLocalizacaoRepository

class InventarioService:

    @staticmethod
    def gerar_codigo(db: Session) -> str:
        ultimo = (
            db.query(Inventario)
            .order_by(Inventario.id.desc())
            .first()
        )

        if ultimo is None:
            return "INV-000001"

        numero = int(ultimo.codigo.split("-")[1]) + 1

        return f"INV-{numero:06d}"

    @staticmethod
    def abrir(
        db: Session,
        dados: InventarioCreate,
        usuario_id: int,
    ) -> Inventario:

        inventario = Inventario(
            codigo=InventarioService.gerar_codigo(db),
            descricao=dados.descricao,
            tipo=dados.tipo,
            observacao=dados.observacao,
            usuario_abertura_id=usuario_id,
            status="ABERTO",
            data_abertura=datetime.now(),
        )

        db.add(inventario)
        db.flush()

        produtos = (
            db.query(ProdutoLocalizacao)
            .all()
        )

        ordem = 1

        for produto in produtos:

            item = InventarioItem(
                inventario_id=inventario.id,
                ordem_contagem=ordem,
                produto_localizacao_id=produto.id,
                produto_sku=produto.produto_sku,
                descricao_produto=produto.produto.descricao,
                localizacao_codigo=produto.localizacao.codigo,
                quantidade_esperada=produto.quantidade,
                status="PENDENTE",
            )

            db.add(item)

            ordem += 1

        db.commit()
        db.refresh(inventario)

        return inventario

    @staticmethod
    def contar(
        db: Session,
        inventario_id: int,
        dados: InventarioContagemRequest,
        usuario_id: int,
    ):

        inventario = (
            db.query(Inventario)
            .filter(
                Inventario.id == inventario_id
            )
            .first()
        )

        if inventario is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Inventário não encontrado.",
            )

        if inventario.status == "FINALIZADO":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Inventário finalizado. Não é permitido realizar novas contagens.",
            )

        item = (
            db.query(InventarioItem)
            .filter(
                InventarioItem.inventario_id == inventario_id,
                InventarioItem.produto_localizacao_id == dados.produto_localizacao_id,
            )
            .first()
        )

        if item is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Item não encontrado neste inventário.",
            )

        contagem = InventarioContagem(
            inventario_item_id=item.id,
            usuario_id=usuario_id,
            quantidade=dados.quantidade,
            tipo="PRIMEIRA",
            origem="WEB",
        )

        db.add(contagem)

        item.quantidade_contada = dados.quantidade

        resultado, divergencia = (
            InventarioService._calcular_resultado(
                item.quantidade_esperada,
                dados.quantidade,
            )
        )

        item.resultado = resultado

        item.divergencia = divergencia

        if resultado == "OK":

            item.status = "FINALIZADO"

            item.contagem_valida = "PRIMEIRA"

            item.necessita_recontagem = False

            item.recontagem_finalizada = False

        else:

            item.status = "RECONTAGEM"

            item.contagem_valida = None

            item.necessita_recontagem = True

            item.recontagem_finalizada = False
        item.usuario_contagem_id = usuario_id
        item.contado_em = datetime.now()

        if inventario.status == "ABERTO":
            inventario.status = "EM_CONTAGEM"

        item.ajuste_aplicado = False
        
        InventarioContagemRepository.criar(
            db=db,
            inventario_item_id=item.id,
            usuario_id=usuario_id,
            quantidade=dados.quantidade,
            tipo="PRIMEIRA",
        )

        db.commit()

        db.refresh(item)

        return item

    @staticmethod
    def recontar(
        db: Session,
        inventario_id: int,
        dados: InventarioRecontagemRequest,
        usuario_id: int,
    ):

        inventario = InventarioRepository.buscar_por_id(
            db=db,
            inventario_id=inventario_id,
        )

        if inventario is None:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Inventário não encontrado.",
            )

        if inventario.status == "FINALIZADO":

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Inventário finalizado. Não é permitido realizar novas contagens.",
            )

        item = InventarioItemRepository.buscar_por_inventario_e_produto(
            db=db,
            inventario_id=inventario.id,
            produto_localizacao_id=dados.produto_localizacao_id,
        )

        if item is None:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Item não encontrado.",
            )

        if item.status != "RECONTAGEM":

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Este item não está aguardando recontagem.",
            )

        resultado, divergencia = InventarioService._calcular_resultado(
            item.quantidade_esperada,
            dados.quantidade,
        )

        item.quantidade_contada = dados.quantidade
        item.divergencia = divergencia
        item.resultado = resultado

        item.contagem_valida = "SEGUNDA"

        if resultado == "OK":

            item.status = "FINALIZADO"

        else:

            item.status = "PENDENTE_APROVACAO"

        item.necessita_recontagem = False
        item.recontagem_finalizada = True

        item.usuario_contagem_id = usuario_id
        item.contado_em = datetime.utcnow()

        db.commit()

        db.refresh(item)

        return item

    @staticmethod
    def aprovar_divergencia(
        db: Session,
        inventario_id: int,
        dados: InventarioAprovacaoRequest,
        usuario_id: int,
    ):

        inventario = InventarioRepository.buscar_por_id(
            db=db,
            inventario_id=inventario_id,
        )

        if inventario is None:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Inventário não encontrado.",
            )

        item = InventarioItemRepository.buscar_por_inventario_e_produto(
            db=db,
            inventario_id=inventario.id,
            produto_localizacao_id=dados.produto_localizacao_id,
        )

        if item is None:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Item não encontrado.",
            )

        if item.status != "PENDENTE_APROVACAO":

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Este item não está aguardando aprovação.",
            )

        if dados.aprovado:

            item.status = "FINALIZADO"

        else:

            item.status = "RECONTAGEM"

            item.necessita_recontagem = True

            item.recontagem_finalizada = False

        db.commit()

        db.refresh(item)

        return item

    @staticmethod
    def finalizar(
        db: Session,
        inventario_id: int,
        usuario_id: int,
    ):

        inventario = (
            db.query(Inventario)
            .filter(
                Inventario.id == inventario_id
            )
            .first()
        )

        if inventario is None:
            raise ValueError(
                "Inventário não encontrado."
            )

        if inventario.status == "FINALIZADO":
            raise ValueError(
                "Inventário já está finalizado."
            )

        inventario.status = "FINALIZADO"

        inventario.usuario_fechamento_id = usuario_id

        inventario.data_fechamento = datetime.now()

        db.commit()

        db.refresh(inventario)

        return inventario

    @staticmethod
    def gerar_ajustes(
        db: Session,
        inventario_id: int,
        usuario_id: int,
    ):

        inventario = (
            db.query(Inventario)
            .filter(
                Inventario.id == inventario_id
            )
            .first()
        )

        if inventario is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Inventário não encontrado.",
            )

        if inventario.status != "FINALIZADO":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="O inventário precisa estar FINALIZADO para gerar ajustes.",
            )

        # Verifica se os ajustes já foram gerados anteriormente
        itens = InventarioItemRepository.listar_por_inventario(
            db=db,
            inventario_id=inventario.id,
        )

        if any(item.ajuste_aplicado for item in itens):

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Os ajustes deste inventário já foram gerados.",
            )

        if InventarioItemRepository.existe_recontagem_pendente(
            db=db,
            inventario_id=inventario.id,
        ):

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Existem itens aguardando recontagem.",
            )

        itens = InventarioItemRepository.listar_por_inventario(
            db=db,
            inventario_id=inventario.id,
        )

        ajustes = []

        for item in itens:

            if item.ajuste_aplicado:
                continue

            produto_localizacao = (
                ProdutoLocalizacaoRepository(db)
                .buscar_por_id(
                    item.produto_localizacao_id
                )
            )

            if produto_localizacao is None:
                continue

            produto_localizacao.quantidade = (
                item.quantidade_contada
            )

            if item.divergencia is None:
                continue

            produto_localizacao = (
                db.query(ProdutoLocalizacao)
                .filter(
                    ProdutoLocalizacao.id == item.produto_localizacao_id
                )
                .first()
            )

            if produto_localizacao is None:
                continue

            if item.divergencia == 0:
                item.ajuste_aplicado = True
                continue

            if item.divergencia > 0:

                tipo_movimentacao = "AJUSTE_POSITIVO"

                produto_localizacao.quantidade += item.divergencia

                quantidade_movimentada = item.divergencia

            else:

                tipo_movimentacao = "AJUSTE_NEGATIVO"

                produto_localizacao.quantidade -= abs(
                    item.divergencia
                )

                quantidade_movimentada = abs(
                    item.divergencia
                )

            movimentacao = MovimentacaoEstoque(
                produto_sku=item.produto_sku,
                localizacao_id=produto_localizacao.localizacao_id,
                tipo_movimentacao=tipo_movimentacao,
                quantidade=quantidade_movimentada,
                observacao=(
                    f"Ajuste automático do inventário "
                    f"{inventario.codigo}"
                ),
                usuario=str(usuario_id),
            )

            db.add(movimentacao)

            item.ajuste_aplicado = True

            ajustes.append(
                {
                    "item": item.id,
                    "sku": item.produto_sku,
                    "tipo": tipo_movimentacao,
                    "quantidade": quantidade_movimentada,
                }
            )

        inventario.status = "AJUSTADO"

        db.commit()

        return ajustes

    @staticmethod
    def listar(
        db: Session,
    ):

        return InventarioRepository.listar(
            db=db,
        )
    
    @staticmethod
    def buscar_por_id(
        db: Session,
        inventario_id: int,
    ):

        inventario = InventarioRepository.buscar_por_id(
            db=db,
            inventario_id=inventario_id,
        )

        if inventario is None:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Inventário não encontrado.",
            )

        if inventario.status == "FINALIZADO":

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Inventário finalizado. Não é permitido realizar novas contagens.",
            )

        return inventario

    @staticmethod
    def listar_itens(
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

        inventario = InventarioRepository.buscar_por_id(
            db=db,
            inventario_id=inventario_id,
        )

        if inventario is None:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Inventário não encontrado.",
            )

        total, itens = InventarioItemRepository.listar_por_inventario(
            db=db,
            inventario_id=inventario_id,
            status=status,
            resultado=resultado,
            busca=busca,
            pagina=pagina,
            itens_por_pagina=itens_por_pagina,
            ordenar=ordenar,
            ordem=ordem,
            somente_divergencia=somente_divergencia,
        )

        return InventarioItemPaginaResponse(
            pagina=pagina,
            itens_por_pagina=itens_por_pagina,
            total=total,
            total_paginas=(
                (total + itens_por_pagina - 1)
                // itens_por_pagina
            ),
            itens=itens,
        )

    @staticmethod
    def dashboard(
        db: Session,
        inventario_id: int,
    ):

        inventario = InventarioRepository.buscar_por_id(
            db=db,
            inventario_id=inventario_id,
        )

        if inventario is None:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Inventário não encontrado.",
            )

        itens = InventarioItemRepository.dashboard(
            db=db,
            inventario_id=inventario_id,
        )

        total_itens = len(itens)

        pendentes = sum(
            1 for item in itens
            if item.status == "PENDENTE"
        )

        contados = sum(
            1
            for item in itens
            if item.status == "FINALIZADO"
        )

        recontagem = sum(
            1
            for item in itens
            if item.status == "RECONTAGEM"
        )

        ok = sum(
            1 for item in itens
            if item.resultado == "OK"
        )

        faltas = sum(
            1 for item in itens
            if item.resultado == "FALTA"
        )

        sobras = sum(
            1 for item in itens
            if item.resultado == "SOBRA"
        )

        aprovados = sum(
            1
            for item in itens
            if item.status == "APROVADO"
        )

        reprovados = sum(
            1
            for item in itens
            if item.status == "REPROVADO"
        )

        ajustados = sum(
            1
            for item in itens
            if item.ajuste_aplicado
        )

        divergencias = faltas + sobras

        percentual_concluido = 0

        if total_itens > 0:
            percentual_concluido = round(
                (contados / total_itens) * 100,
                2,
            )

        percentual_divergencia = 0

        if total_itens > 0:
            percentual_divergencia = round(
                (divergencias / total_itens) * 100,
                2,
            )

        return InventarioDashboardResponse(

            inventario=InventarioDashboardInfo(

                id=inventario.id,
                codigo=inventario.codigo,
                descricao=inventario.descricao,
                status=inventario.status,
                tipo=inventario.tipo,

            ),

            resumo=InventarioDashboardResumo(

                total_itens=total_itens,
                pendentes=pendentes,
                contados=contados,
                recontagem=recontagem,
                aprovados=aprovados,
                reprovados=reprovados,
                ajustados=ajustados,

            ),

            resultado=InventarioDashboardResultado(

                ok=ok,
                faltas=faltas,
                sobras=sobras,

            ),

            percentuais=InventarioDashboardPercentuais(

                concluido=percentual_concluido,
                divergencia=percentual_divergencia,

            ),
        )
    
    @staticmethod
    def _calcular_resultado(
        quantidade_esperada: int,
        quantidade_contada: int,
    ):

        divergencia = (
            quantidade_contada - quantidade_esperada
        )

        if divergencia == 0:
            return "OK", divergencia

        if divergencia > 0:
            return "SOBRA", divergencia

        return "FALTA", divergencia

    @staticmethod
    def _calcular_resultado(
        quantidade_esperada: int,
        quantidade_contada: int,
    ):

        divergencia = (
            quantidade_contada
            - quantidade_esperada
        )

        if divergencia == 0:

            return (
                "OK",
                divergencia,
            )

        if divergencia > 0:

            return (
                "SOBRA",
                divergencia,
            )

        return (
            "FALTA",
            divergencia,
        )