from fastapi import HTTPException

import asyncio

from config.database.database_connection import db_helper
from models.models import Heroes
from sqlalchemy import select

async def insert_heroes(heroes):

    async with db_helper.get_db_session() as session:
        for i in range(len(heroes)):
            name, full_name, intellegence, strength, speed, power = heroes[i]['name'], heroes[i]['biography']['full-name'], heroes[i]['powerstats']['intelligence'], heroes[i]['powerstats']['strength'], heroes[i]['powerstats']['speed'], heroes[i]['powerstats']['power']
            query = select(Heroes).where(
                Heroes.name == name,
                Heroes.intellegence == intellegence,
                Heroes.strength == strength,
                Heroes.speed == speed,
                Heroes.power == power
            )

            heroess = await session.execute(query)

            heroes_ = list(heroess.scalars().all())

            if not(heroes_):

                new_hero = Heroes(
                    name=name,
                    full_name=full_name,
                    intellegence=int(intellegence) if intellegence != 'null' else 0,
                    strength=int(strength) if strength != 'null' else 0,
                    speed=int(speed) if speed != 'null' else 0,
                    power=int(power) if power != 'null' else 0
                )

                session.add(new_hero)

        await session.commit()

