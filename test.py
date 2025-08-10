import pytest
import aiohttp
import asyncio
import json

class TestHeroAPI:
    @pytest.mark.asyncio
    async def test_create_hero(self):
        async with aiohttp.ClientSession() as session:
            async with session.post(
                f'http://localhost:8000/hero', json={"name": "Flash"}) as response:
                assert response.status == 200
                assert json.loads(await response.text()) == {"response": "success"}

    @pytest.mark.asyncio
    async def test_get_hero(self):
        async with aiohttp.ClientSession() as session:
            async with session.get(
                f'http://localhost:8000/hero?name=Batman&intellegence=19') as response:
                assert response.status == 200
                assert len(json.loads(await response.text())['response'])>0


async def starter():


    maw = TestHeroAPI()

    await asyncio.gather(maw.test_create_hero(), maw.test_get_hero())


asyncio.run(starter())