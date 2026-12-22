import unittest
from pathlib import Path

from fridgemate.scraper import parse_recipe


class RecipeTests(unittest.TestCase):
    def test_extracts_recipe_from_graph(self):
        html = Path("examples/recipe.html").read_text(encoding="utf-8")
        recipe = parse_recipe(html, "example")
        self.assertEqual(recipe["name"], "ข้าวผัดไข่")
        self.assertIn("ไข่", recipe["ingredients"])
        self.assertEqual(recipe["source_url"], "example")

    def test_skips_invalid_json(self):
        html = '<script type="application/ld+json">{bad}</script>'
        with self.assertRaises(ValueError):
            parse_recipe(html, "example")


if __name__ == "__main__":
    unittest.main()
