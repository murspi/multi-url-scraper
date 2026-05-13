import asyncio
import httpx
import time

async def fetch_page(client, url):
    try:
        start = time.perf_counter()
        response = await client.get(url, timeout=10)
        duration = time.perf_counter() - start
        response.raise_for_status()

        data = response.json()

        return {
            "url": url,
            "title": data.get("title", "No title found"),
            "excerpt": data.get("extract", "")[:200],
            "status": response.status_code,
            "duration": round(duration, 3),
            "error": None
        }

    except Exception as e:
        return {
            "url": url,
            "title": None,
            "excerpt": None,
            "status": None,
            "duration": None,
            "error": str(e)
        }


async def scrape_all(urls):
    headers = {
        "User-Agent": "learning-scraper/1.0 (https://example.com; myemail@example.com)"
    }
    async with httpx.AsyncClient(headers=headers) as client:
        tasks = [fetch_page(client, url) for url in urls]
        results = await asyncio.gather(*tasks)
    return results