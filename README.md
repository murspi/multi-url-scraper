# Multi-URL Async Scraper

## What it does
Scrapes 50 Wikipedia articles concurrently using async/await,
comparing performance against synchronous requests.

## Stack
- Python 3.11+
- httpx — async HTTP client
- asyncio — concurrency engine
- BeautifulSoup4 — HTML parsing
- requests — sync baseline for benchmark

## Setup
```bash
git clone multi-url-scraper
cd multi-url-scraper
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Run
```bash
# Run the scraper
python main.py

# Run sync vs async benchmark
python main.py benchmark
```

## Results
- 50 pages scraped concurrently
- Async is typically 5-10x faster than sync
- Output saved to results_TIMESTAMP.json