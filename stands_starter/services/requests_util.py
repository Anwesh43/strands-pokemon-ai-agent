import requests
import threading
import aiohttp
import asyncio


def getCall(url: str):
    res = requests.get(url)
    data = res.json()
    res.close()
    return data


async def getAsyncCall(session: aiohttp.ClientSession, url: str):
    async with session.get(url) as response:
        return await response.json()


async def parallel(urls: list[str]):
    async with aiohttp.ClientSession() as session:
        response = await asyncio.gather(*[getAsyncCall(session=session, url=url) for url in urls])
        return response
