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


    @staticmethod
    def _relative_luminance(color):
        channels = [int(color[index:index + 2], 16) / 255 for index in (1, 3, 5)]
        linear = [
            value / 12.92 if value <= 0.04045
            else ((value + 0.055) / 1.055) ** 2.4
            for value in channels
        ]
        return sum(value * weight for value, weight in zip(linear, (0.2126, 0.7152, 0.0722)))

    @classmethod
    def _contrast_ratio(cls, first, second):
        high, low = sorted(
            (cls._relative_luminance(first), cls._relative_luminance(second)),
            reverse=True,
        )
        return (high + 0.05) / (low + 0.05)

    def test_foreground_and_muted_text_meet_wcag_aa_contrast(self):
        for theme_id, theme in self.registry["themes"].items():
            with self.subTest(theme=theme_id):
                colors = theme["colors"]
                for text_token in ("foreground", "muted"):
                    for surface_token in ("background", "surface"):
                        self.assertGreaterEqual(
                            self._contrast_ratio(colors[text_token], colors[surface_token]),
                            4.5,
                            f"{theme_id}: {text_token} on {surface_token} is below 4.5:1",
                        )

    def test_liquid_glass_requires_accessibility_fallbacks(self):
        effects = self.registry["themes"]["liquid-glass"]["effects"]
        self.assertTrue(effects["opaqueFallbackRequired"])
        self.assertTrue(effects["reducedTransparencyFallbackRequired"])


if __name__ == "__main__":
    unittest.main()
