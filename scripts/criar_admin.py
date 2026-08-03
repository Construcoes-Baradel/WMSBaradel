from getpass import getpass

from sqlalchemy.orm import Session

from app.auth.security import gerar_hash
from app.core.database import SessionLocal
from app.usuario.model import Usuario
from app.usuario.repository import UsuarioRepository


def main():

    db: Session = SessionLocal()

    try:

        print("\n=== Criação do Administrador do WMS ===\n")

        nome = input("Nome: ").strip()
        login = input("Login: ").strip()
        senha = getpass("Senha: ")

        usuario_existente = UsuarioRepository.buscar_por_login(
            db=db,
            login=login,
        )

        if usuario_existente:
            print("\nJá existe um usuário com esse login.")
            return

        administrador = Usuario(
            nome=nome,
            login=login,
            senha_hash=gerar_hash(senha),
            ativo=True,
            administrador=True,
        )

        UsuarioRepository.criar(
            db=db,
            usuario=administrador,
        )

        db.commit()
        db.refresh(administrador)

        print("\nAdministrador criado com sucesso!")
        print(f"ID: {administrador.id}")
        print(f"Login: {administrador.login}")

    finally:

        db.close()


if __name__ == "__main__":
    main()