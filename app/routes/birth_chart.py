from fastapi import APIRouter
from app.models import BirthChartRequest
from app.services import generate_birth_chart

router = APIRouter(prefix='/api', tags=['Birth Chart'])

@router.post('/birth-chart')
def calculate_birth_chart(payload: BirthChartRequest):
    return generate_birth_chart(payload)
