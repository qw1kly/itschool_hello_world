from fastapi import APIRouter, Depends, Query

from models.models import HeroGet
from utils.hero_getter import hero_filter


router = APIRouter()

@router.get('/hero')
async def get_hero(name: str = Query(None),
    intellegence: int = Query(None),
    strength: int = Query(None),
    speed: int = Query(None),
    power: int = Query(None)):
    heros = await hero_filter(HeroGet(
        name=name,
        intellegence=intellegence,
        strength=strength,
        speed=speed,
        power=power
    ))
    return {"response": heros}