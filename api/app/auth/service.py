from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.auth.jwt import criar_access_token
from app.auth.schema import LoginRequest, LoginResponse
from app.auth.security import verificar_senha

from app.usuario.repository import UsuarioRepository


class AuthService:

    @staticmethod
    def login(
        db: Session,
        dados: LoginRequest,
    ) -> LoginResponse:

        usuario = UsuarioRepository.buscar_por_login(
            db=db,
            login=dados.login,
        )

        if not usuario:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Login ou senha inválidos.",
            )

        if not usuario.ativo:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Usuário inativo.",
            )

        if not verificar_senha(
            dados.senha,
            usuario.senha_hash,
        ):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Login ou senha inválidos.",
            )

        token = criar_access_token(
            {
                "sub": usuario.login,
                "usuario_id": usuario.id,
                "administrador": usuario.administrador,
            }
        )

        return LoginResponse(
            access_token=token,
        )