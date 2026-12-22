import argparse
import json
from pathlib import Path

import requests

from .scraper import parse_recipe, scrape_recipe


def main():
    parser = argparse.ArgumentParser(description="Extract recipe metadata")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--url", help="Public recipe page URL")
    source.add_argument("--html", type=Path, help="Local HTML file for offline practice")
    parser.add_argument("--output", type=Path, default=Path("data/recipe.json"))
    args = parser.parse_args()
    try:
        if args.html:
            recipe = parse_recipe(args.html.read_text(encoding="utf-8"), str(args.html))
        else:
            recipe = scrape_recipe(args.url)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(recipe, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Saved to {args.output}")
    except (OSError, ValueError, requests.RequestException) as exc:
        parser.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
