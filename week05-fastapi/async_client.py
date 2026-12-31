import asyncio
import time
import httpx

URL = "http://127.0.0.1:8000/slow"

def one_by_one():
    for _ in range(3):
        httpx.get(URL)

async def together():
    async with httpx.AsyncClient() as client:
        tasks = [client.get(URL) for _ in range(3)]     # prepare three requests
        await asyncio.gather(*tasks)                    # send them all and wait once

start = time.perf_counter()
one_by_one()
print("one by one:", round(time.perf_counter() - start, 1))

start = time.perf_counter()
asyncio.run(together())
print("together:", round(time.perf_counter() - start, 1))