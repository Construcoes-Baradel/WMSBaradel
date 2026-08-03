from sqlalchemy.orm import Session

from app.usuario.model import Usuario


class UsuarioRepository:

    @staticmethod
    def criar(
        db: Session,
        usuario: Usuario,
    ) -> Usuario:

        db.add(usuario)
        db.flush()

        return usuario

    @staticmethod
    def buscar_por_id(
        db: Session,
        usuario_id: int,
    ) -> Usuario | None:

        return (
            db.query(Usuario)
            .filter(Usuario.id == usuario_id)
            .first()
        )

    @staticmethod
    def buscar_por_login(
        db: Session,
        login: str,
    ) -> Usuario | None:

        return (
            db.query(Usuario)
            .filter(Usuario.login == login)
            .first()
        )

    @staticmethod
    def listar(
        db: Session,
    ) -> list[Usuario]:

        return (
            db.query(Usuario)
            .order_by(Usuario.nome)
            .all()
        )

    @staticmethod
    def excluir(
        db: Session,
        usuario: Usuario,
    ):

        db.delete(usuario)