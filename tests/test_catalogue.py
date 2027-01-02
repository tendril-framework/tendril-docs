import sys
import tempfile
import unittest
from pathlib import Path

from sphinx.errors import ConfigError

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "docs" / "_ext"))
from tendril_catalogue import render  # noqa: E402


class CatalogueTests(unittest.TestCase):
    def render_text(self, text: str) -> str:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "catalogue.toml"
            path.write_text(text, encoding="utf-8")
            return render(path)

    def test_public_entries(self) -> None:
        result = render(ROOT / "docs" / "catalogue.toml")
        self.assertIn(
            "https://docs.tendril.link/projects/tendril-utils-yaml/en/latest/", result
        )
        self.assertIn("https://pypi.org/project/tendril-utils-yaml/", result)
        core = "https://docs.tendril.link/projects/tendril-utils-core/en/latest/"
        for page in ("", "usage/standalone.html", "api/index.html"):
            self.assertIn(core + page, result)
        self.assertNotIn("tendril-utils-core.readthedocs.io", result)
        self.assertNotIn("tendril-example", result)
        self.assertNotIn("pypi.org/project/tendril-workflows/", result)

    def test_order_and_grouping(self) -> None:
        result = self.render_text(
            '[one]\ncategory="Tools"\nsummary="First"\n'
            '[two]\ncategory="Libraries"\nsummary="Second"\n'
            '[three]\ncategory="Tools"\nsummary="Third"\n'
        )
        self.assertEqual(result.count("Tools"), 1)
        self.assertLess(result.index("First"), result.index("Third"))
        self.assertLess(result.index("Third"), result.index("Second"))

    def test_invalid_entries_fail_the_build(self) -> None:
        entry = '[item]\ncategory="Tools"\nsummary="Example"\n'
        for invalid in (
            "",
            "[item]",
            entry * 2,
            entry + 'docs="file:///tmp/"',
            entry + 'api="api.html"',
            entry + "pipy=true",
            entry + 'pypi="yes"',
        ):
            with self.subTest(invalid=invalid), self.assertRaises(ConfigError):
                self.render_text(invalid)
