from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.fornecedor.model import Fornecedor
from app.fornecedor.repository import FornecedorRepository
from app.fornecedor.schema import (
    FornecedorCreate,
    FornecedorUpdate,
)


class FornecedorService:

    @staticmethod
    def listar(
        db: Session,
    ):

        return FornecedorRepository.listar(db)

    @staticmethod
    def listar_ativos(
        db: Session,
    ):

        return FornecedorRepository.listar_ativos(db)

    @staticmethod
    def criar(
        db: Session,
        dados: FornecedorCreate,
    ):

        nome = dados.nome.strip().upper()

        fornecedor_existente = FornecedorRepository.buscar_por_nome(
            db,
            nome,
        )

        if fornecedor_existente:
            raise HTTPException(
                status_code=400,
                detail="Já existe um fornecedor com esse nome.",
            )

        fornecedor = Fornecedor(
            nome=nome,
        )

        return FornecedorRepository.criar(
            db,
            fornecedor,
        )

    @staticmethod
    def atualizar(
        db: Session,
        fornecedor_id: int,
        dados: FornecedorUpdate,
    ):

        fornecedor = FornecedorRepository.buscar_por_id(
            db,
            fornecedor_id,
        )

        nome = dados.nome.strip().upper()

        if not fornecedor:
            raise HTTPException(
                status_code=404,
                detail="Fornecedor não encontrado.",
            )

        fornecedor_mesmo_nome = FornecedorRepository.buscar_por_nome(
            db,
            nome,
        )

        if (
            fornecedor_mesmo_nome
            and fornecedor_mesmo_nome.id != fornecedor.id
        ):
            raise HTTPException(
                status_code=400,
                detail="Já existe um fornecedor com esse nome.",
            )

        fornecedor.nome = nome
        fornecedor.ativo = dados.ativo

        return FornecedorRepository.atualizar(
            db,
            fornecedor,
        )