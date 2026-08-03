from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.auth.dependencies import get_admin_user
from app.core.database import get_db

from app.usuario.model import Usuario
from app.usuario.schema import (
    UsuarioCreate,
    UsuarioResponse,
)

from app.usuario.service import UsuarioService


router = APIRouter(
    prefix="/usuarios",
    tags=["Usuários"],
)


@router.post(
    "/",
    response_model=UsuarioResponse,
    status_code=201,
)
def criar_usuario(
    dados: UsuarioCreate,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(get_admin_user),
):

    return UsuarioService.criar(
        db=db,
        dados=dados,
    )


@router.get(
    "/",
    response_model=list[UsuarioResponse],
)
def listar_usuarios(
    db: Session = Depends(get_db),
    admin: Usuario = Depends(get_admin_user),
):

    return UsuarioService.listar(db)


@router.get(
    "/{usuario_id}",
    response_model=UsuarioResponse,
)
def buscar_usuario(
    usuario_id: int,
    db: Session = Depends(get_db),
    admin: Usuario = Depends(get_admin_user),
):

    return UsuarioService.buscar_por_id(
        db=db,
        usuario_id=usuario_id,
    )