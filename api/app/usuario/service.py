from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.auth.security import gerar_hash
from app.usuario.model import Usuario
from app.usuario.repository import UsuarioRepository
from app.usuario.schema import UsuarioCreate


class UsuarioService:

    @staticmethod
    def criar(
        db: Session,
        dados: UsuarioCreate,
    ) -> Usuario:

        usuario_existente = UsuarioRepository.buscar_por_login(
            db=db,
            login=dados.login,
        )

        if usuario_existente:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Login já cadastrado.",
            )

        usuario = Usuario(
            nome=dados.nome,
            login=dados.login,
            senha_hash=gerar_hash(dados.senha),
            ativo=True,
            administrador=dados.administrador,
        )

        UsuarioRepository.criar(
            db=db,
            usuario=usuario,
        )

        db.commit()
        db.refresh(usuario)

        return usuario

    @staticmethod
    def listar(
        db: Session,
    ) -> list[Usuario]:

        return UsuarioRepository.listar(db)

    @staticmethod
    def buscar_por_id(
        db: Session,
        usuario_id: int,
    ) -> Usuario:

        usuario = UsuarioRepository.buscar_por_id(
            db=db,
            usuario_id=usuario_id,
        )

        if not usuario:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Usuário não encontrado.",
            )

        return usuario