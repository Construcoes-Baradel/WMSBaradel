from pydantic import BaseModel


class DashboardResponse(BaseModel):

    trocas_pendentes: int

    trocas_em_guia: int

    trocas_finalizadas: int

    guias_pendentes: int

    guias_enviadas: int

    guias_finalizadas: int

    guias_canceladas: int