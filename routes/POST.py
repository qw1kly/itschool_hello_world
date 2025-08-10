from fastapi import APIRouter, Depends

from models.models import Hero
from utils.hero_getter import api_requets

router = APIRouter()

@router.post('/hero')
async def set_hero(hero: Hero = Depends(api_requets)):
    return {"response": "success"}