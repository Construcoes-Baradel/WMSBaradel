from pydantic_settings import BaseSettings, SettingsConfigDict


class Configuracao(BaseSettings):

    db_host: str
    db_port: int
    db_name: str
    db_user: str
    db_password: str

    DEV_MODE: bool = False

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )


config = Configuracao()

print(f"DEV_MODE = {config.DEV_MODE}")