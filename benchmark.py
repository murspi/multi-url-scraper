import time
import asyncio
import requests
from scraper import scrape_all

def fetch_sync(urls):
    headers = {
        "User-Agent": "learning-scraper/1.0 (https://example.com; myemail@example.com)"
    }
    results = []
    for url in urls:
        try:
            response = requests.get(url, headers=headers, timeout=10)
            results.append({
                "url": url,
                "status": response.status_code,
                "error": None
            })
        except Exception as e:
            results.append({
                "url": url,
                "status": None,
                "error": str(e)
            })
    return results


def run_benchmark(urls):
    print(f"Benchmarking {len(urls)} URLs...\n")

    print("Running SYNC...")
    sync_start = time.perf_counter()
    sync_results = fetch_sync(urls)
    sync_duration = time.perf_counter() - sync_start
    print(f"Sync done:  {sync_duration:.2f}s")

    print("Running ASYNC...")
    async_start = time.perf_counter()
    async_results = asyncio.run(scrape_all(urls))
    async_duration = time.perf_counter() - async_start
    print(f"Async done: {async_duration:.2f}s")

    speedup = sync_duration / async_duration
    print("\n" + "="*50)
    print(f"SYNC:     {sync_duration:.2f}s")
    print(f"ASYNC:    {async_duration:.2f}s")
    print(f"SPEEDUP:  {speedup:.1f}x faster with async")
    print("="*50)

    return {
        "sync_duration": sync_duration,
        "async_duration": async_duration,
        "speedup": speedup,
        "sync_results": sync_results,
        "async_results": async_results
    }