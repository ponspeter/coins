from fastapi import APIRouter
from app.services.coins import get_rates as get_rates_service

router = APIRouter()

@router.get("/coins", tags=["coins"])
async def get_rates():
    data = await get_rates_service()
    return data