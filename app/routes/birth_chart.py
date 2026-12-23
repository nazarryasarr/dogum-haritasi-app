from fastapi import APIRouter

from app.models import BirthChartRequest
from app.services import BirthChartService

router = APIRouter(prefix="/api", tags=["Birth Chart"])
birth_chart_service = BirthChartService()


@router.post("/birth-chart")
def calculate_birth_chart(payload: BirthChartRequest):
    return birth_chart_service.generate_birth_chart(payload)
