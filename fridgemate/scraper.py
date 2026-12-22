"""Extract recipe metadata from a page's schema.org JSON-LD."""

import json
from urllib.parse import urlparse
from urllib.robotparser import RobotFileParser

import requests
from bs4 import BeautifulSoup

USER_AGENT = "FridgeMateStudent/1.0"


def find_recipe(value):
    """Search JSON-LD objects, arrays and @graph entries for a Recipe."""
    if isinstance(value, dict):
        types = value.get("@type", [])
        if isinstance(types, str):
            types = [types]
        if isinstance(types, list) and any(
            isinstance(t, str) and t.rsplit("/", 1)[-1] == "Recipe" for t in types
        ):
            return value
        for child in value.values():
            found = find_recipe(child)
            if found is not None:
                return found
    elif isinstance(value, list):
        for child in value:
            found = find_recipe(child)
            if found is not None:
                return found
    return None


def parse_recipe(html, source_url):
    soup = BeautifulSoup(html, "html.parser")
    for script in soup.select('script[type="application/ld+json"]'):
        try:
            recipe = find_recipe(json.loads(script.get_text()))
        except (ValueError, TypeError):
            continue
        if recipe is not None:
            ingredients = recipe.get("recipeIngredient", [])
            if isinstance(ingredients, str):
                ingredients = [ingredients]
            if not isinstance(ingredients, list):
                ingredients = []
            return {
                "name": recipe.get("name", ""),
                "ingredients": [i for i in ingredients if isinstance(i, str)],
                "source_url": source_url,
            }
    raise ValueError("No schema.org Recipe found on this page.")


def scrape_recipe(url):
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError("Use a full http or https URL.")
    robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"
    headers = {"User-Agent": USER_AGENT}
    robots_response = requests.get(robots_url, headers=headers, timeout=20)
    if robots_response.status_code == 404:
        rules = []
    else:
        robots_response.raise_for_status()
        rules = robots_response.text.splitlines()
    robots = RobotFileParser()
    robots.parse(rules)
    if not robots.can_fetch(USER_AGENT, url):
        raise ValueError("This site's robots.txt does not allow this request.")
    response = requests.get(url, headers=headers, timeout=20)
    response.raise_for_status()
    return parse_recipe(response.text, response.url)
