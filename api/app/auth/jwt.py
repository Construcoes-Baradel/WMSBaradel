from datetime import datetime, timedelta, timezone

from jose import JWTError, jwt

# IMPORTANTE:
# Depois vamos mover essas configurações para um arquivo de configuração (.env).
# Por enquanto, deixe assim para facilitar os testes.

SECRET_KEY = "troque_esta_chave_por_uma_chave_bem_segura"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 480  # 8 horas


def criar_access_token(data: dict) -> str:
    """
    Gera um token JWT.
    """
    payload = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload.update({"exp": expire})

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM,
    )


def validar_token(token: str) -> dict:
    """
    Valida um token JWT e retorna seu payload.
    """
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM],
        )

        return payload

    except JWTError:
        return {}