import asyncio
from urls import URLS
from scraper import scrape_all
from results import save_results, print_summary
from benchmark import run_benchmark
import time

def run_scraper():
    print(f"Starting scrape of {len(URLS)} URLs...\n")


    start = time.perf_counter()
    results = asyncio.run(scrape_all(URLS))
    duration = time.perf_counter() - start

    print_summary(results, duration)
    save_results(results)


def run_benchmark_mode():
    run_benchmark(URLS)


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "benchmark":
        run_benchmark_mode()
    else:
        run_scraper()