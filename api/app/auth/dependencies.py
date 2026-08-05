from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.auth.jwt import validar_token
from app.core.database import get_db
from app.usuario.model import Usuario
from app.usuario.repository import UsuarioRepository

from app.core.config import config

bearer_scheme = HTTPBearer(auto_error=False)

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: Session = Depends(get_db),
) -> Usuario:

    if config.DEV_MODE:

        usuario = (
            db.query(Usuario)
            .filter(Usuario.id == 1)
            .first()
        )

        return usuario

    if credentials is None:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
        )

    token = credentials.credentials

    payload = validar_token(token)

    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido.",
        )

    usuario_id = payload.get("usuario_id")

    if usuario_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido.",
        )

    usuario = UsuarioRepository.buscar_por_id(
        db=db,
        usuario_id=usuario_id,
    )

    if usuario is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuário não encontrado.",
        )

    return usuario


def get_admin_user(
    usuario: Usuario = Depends(get_current_user),
) -> Usuario:

    if not usuario.administrador:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Apenas administradores podem acessar este recurso.",
        )

    return usuario