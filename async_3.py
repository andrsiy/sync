import asyncio
import aiohttp

RATE_LIMIT = 10
INTERVAL = 1 / RATE_LIMIT

async def fetch(session, url: str) -> str:
    async with session.get(url) as response:
        return await response.text()

async def fetch_multiple(n: int):
    url = "http://google.com"
    async with aiohttp.ClientSession() as session:
        results = []
        for i in range(n):
            if i > 0:
                await asyncio.sleep(INTERVAL)
            results.append(await fetch(session, url))
        return results

if __name__ == "__main__":
    results = asyncio.run(fetch_multiple(20))
    print(f"Получено {len(results)} ответов")
