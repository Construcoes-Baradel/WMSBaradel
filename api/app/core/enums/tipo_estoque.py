from enum import Enum


class TipoEstoque(str, Enum):
    GIRO = "GIRO"
    BRUTO = "BRUTO"