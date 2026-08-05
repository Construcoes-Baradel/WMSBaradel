from enum import Enum


class StatusInventarioItem(str, Enum):

    PENDENTE = "PENDENTE"

    CONTADO = "CONTADO"

    RECONTAGEM = "RECONTAGEM"

    RECONTADO = "RECONTADO"

    FINALIZADO = "FINALIZADO"


class ResultadoInventario(str, Enum):

    OK = "OK"

    FALTA = "FALTA"

    SOBRA = "SOBRA"


class TipoContagem(str, Enum):

    PRIMEIRA = "PRIMEIRA"

    SEGUNDA = "SEGUNDA"

    TERCEIRA = "TERCEIRA"


class ContagemValida(str, Enum):

    PRIMEIRA = "PRIMEIRA"

    SEGUNDA = "SEGUNDA"

    TERCEIRA = "TERCEIRA"