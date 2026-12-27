#!/usr/bin/env python3
"""
Free Live YouTube Search Autocomplete Keyword Crawler (USA / UK / Global).
Queries YouTube's live suggestion endpoint to pull real viewer search phrases
before drafting titles, descriptions, tags, and hooks.
"""

import argparse
import json
import urllib.parse
import urllib.request


def fetch_suggestions(query: str, country: str = "us", lang: str = "en") -> list[str]:
    url = (
        "https://suggestqueries.google.com/complete/search"
        f"?client=firefox&ds=yt&gl={urllib.parse.quote(country)}"
        f"&hl={urllib.parse.quote(lang)}&q={urllib.parse.quote(query)}"
    )
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        return data[1] if isinstance(data, list) and len(data) > 1 else []


def main() -> int:
    parser = argparse.ArgumentParser(description="Pull live YouTube Search autocomplete suggestions.")
    parser.add_argument("seeds", nargs="+", help="Seed keyword phrases (e.g. 'orange cat cooking' 'cat chef')")
    parser.add_argument("--country", default="us", help="Country code (default: us)")
    parser.add_argument("--lang", default="en", help="Language code (default: en)")
    parser.add_argument("--json", dest="as_json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    results = {}
    for seed in args.seeds:
        results[seed] = fetch_suggestions(seed, country=args.country, lang=args.lang)

    if args.as_json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        for seed, items in results.items():
            print(f"[{seed}] ({args.country.upper()}):")
            for item in items:
                print(f"  - {item}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
