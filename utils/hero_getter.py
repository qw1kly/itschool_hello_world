import asyncio
import aiohttp
from fastapi import HTTPException

from config.database.database_connection import db_helper
from crud.create import insert_heroes
from models.models import Hero, HeroGet, Heroes
import json
from sqlalchemy import func, select

async def api_requets(hero: Hero):
    async with aiohttp.ClientSession() as session:
        async with session.get(f'https://superheroapi.com/api/7a0d80d7526e92345be3d7eb939128e1/search/{hero.name}') as response:

            if response.status == 200:

                result = json.loads(await response.text())

                if result['response'] == 'success':
                    return await asyncio.create_task(insert_heroes(result['results']))
                raise HTTPException(status_code=404, detail='Character with given name not found')

            raise HTTPException(status_code=500, detail='Service is not allowed')

async def hero_filter(hero: HeroGet):
    name, intellegence, strength ,speed, power = hero.name, hero.intellegence, hero.strength, hero.speed, hero.power
    async with db_helper.get_db_session() as session:
        if name:
            query = select(Heroes).where(
                Heroes.name == name,
                Heroes.intellegence >= func.coalesce(intellegence, 0),
                Heroes.strength >= func.coalesce(strength, 0),
                Heroes.speed >= func.coalesce(speed, 0),
                Heroes.power >= func.coalesce(power, 0)
            )
        else:
            query = select(Heroes).where(
                Heroes.intellegence >= func.coalesce(intellegence, 0),
                Heroes.strength >= func.coalesce(strength, 0),
                Heroes.speed >= func.coalesce(speed, 0),
                Heroes.power >= func.coalesce(power, 0)
            )
        heroes = await session.execute(query)

        heroes_ = list(heroes.scalars().all())

        return heroes_ if len(heroes_)>0 else HTTPException(404)