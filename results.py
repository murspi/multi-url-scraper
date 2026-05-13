import json
from datetime import datetime

def save_results(results, filename=None):
    """
    Saves the full results list to a JSON file.
    Auto-generates a filename with timestamp if none provided.
    """
    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"results_{timestamp}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"Results saved to {filename}")
    return filename

def print_summary(results, duration_seconds):
    # Prints a human-readable summary of a scrape run.
    total = len(results)
    successful = [r for r in results if r["error"] is None]
    failed = [r for r in results if r["error"] is not None]

    print("\n" + "="*50)
    print("Scrape Compelete")
    print("="*50)
    print(f"Total URLs: {total}")
    print(f"Successful: {len(successful)}")
    print(f"Failed: {len(failed)}")
    print(f"Duration: {duration_seconds:.2f}s")
    print(f"Avg per page: {duration_seconds / total:.2f}s")
    print("="*50)

    # Shows first 3 successful results as a preview
    print("\nPREVIEW (first 3 successful):")
    for r in successful[:3]:
        print(f"\n  Title:   {r['title']}")
        print(f"  URL:     {r['url']}")
        print(f"  EXCERPT: {r['excerpt'][:100]}...")

    # Shows any failures so we know what went wrong
    if failed:
        print(f"\nFAILED URLS:")
        for r in failed:
            print(f"  {r['url']} → {r['error']}")