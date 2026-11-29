import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator


ROOT = Path(__file__).parents[1]


class ThemeRegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = json.loads(
            (ROOT / "tokens" / "themes.json").read_text(encoding="utf-8")
        )
        cls.schema = json.loads(
            (ROOT / "schemas" / "themes.schema.json").read_text(encoding="utf-8")
        )

    def test_schema_is_valid_draft_2020_12(self):
        Draft202012Validator.check_schema(self.schema)

    def test_registry_validates_against_dedicated_schema(self):
        Draft202012Validator(self.schema).validate(self.registry)

    def test_registry_has_exact_official_theme_set(self):
        self.assertEqual(
            set(self.registry["themes"]),
            {"dark", "light", "lamplight", "liquid-glass"},
        )

    def test_all_themes_have_complete_hex_color_tokens(self):
        required = {
            "background", "surface", "border", "foreground",
            "muted", "accent", "accentSoft", "accentDeep",
        }
        for theme_id, theme in self.registry["themes"].items():
            with self.subTest(theme=theme_id):
                self.assertEqual(set(theme["colors"]), required)
                for value in theme["colors"].values():
                    self.assertRegex(value, r"^#[0-9A-Fa-f]{6}$")

    def test_liquid_glass_requires_accessibility_fallbacks(self):
        effects = self.registry["themes"]["liquid-glass"]["effects"]
        self.assertTrue(effects["opaqueFallbackRequired"])
        self.assertTrue(effects["reducedTransparencyFallbackRequired"])


if __name__ == "__main__":
    unittest.main()
