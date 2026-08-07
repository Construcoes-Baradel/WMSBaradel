from sqlalchemy.orm import Session

from app.dashboard.repository import DashboardRepository


class DashboardService:

    @staticmethod
    def obter_dashboard(
        db: Session,
    ):

        return DashboardRepository.obter_indicadores(
            db,
        )