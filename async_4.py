import asyncio
import aiohttp

async def fetch(session, url, semaphore, index, results):
    async with semaphore:
        async with session.get(url) as response:
            status = response.status
            results.append(f"Запрос {index}: {status}")
            print(f"Запрос {index} -> Статус {status}")

async def main(url: str, total_requests: int, max_concurrent: int, output_file: str):
    semaphore = asyncio.Semaphore(max_concurrent)
    results = []

    async with aiohttp.ClientSession() as session:
        tasks = [
            fetch(session, url, semaphore, i + 1, results)
            for i in range(total_requests)
        ]
        await asyncio.gather(*tasks)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("\n".join(results))

    print(f"\nВыполнено {len(results)} запросов. Результаты сохранены в {output_file}")

if __name__ == "__main__":
    URL = "https://example.com/"
    TOTAL_REQUESTS = 50
    MAX_CONCURRENT = 10
    OUTPUT_FILE = "async_4_status.txt"

    asyncio.run(main(URL, TOTAL_REQUESTS, MAX_CONCURRENT, OUTPUT_FILE))
