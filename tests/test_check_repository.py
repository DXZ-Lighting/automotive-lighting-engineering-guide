import importlib.util
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_repository.py"
spec = importlib.util.spec_from_file_location("check_repository", SCRIPT)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


class LinkValidationTests(unittest.TestCase):
    def test_relative_links_ignore_external_urls(self):
        links = list(checker.local_links("[guide](docs/01.md) and [site](https://dxzchina.com/)"))
        self.assertEqual(links, ["docs/01.md"])

    def test_local_parent_directory_links_are_supported(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            (root / "docs").mkdir()
            (root / "README.md").write_text("See [guide](docs/guide.md).", encoding="utf-8")
            (root / "CHANGELOG.md").write_text("See [data](data/README.md).", encoding="utf-8")
            (root / "data").mkdir()
            (root / "data" / "README.md").write_text("Example data.", encoding="utf-8")
            (root / "docs" / "guide.md").write_text("See [data](../data/README.md).", encoding="utf-8")
            errors = []
            checker.check_local_links(errors, root=root)
            self.assertEqual(errors, [])

    def test_broken_or_escaping_links_fail(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            (root / "README.md").write_text("See [missing](docs/no.md).", encoding="utf-8")
            (root / "CHANGELOG.md").write_text("See [outside](../../outside.txt).", encoding="utf-8")
            errors = []
            checker.check_local_links(errors, root=root)
            self.assertTrue(any("broken local link" in message for message in errors))
            self.assertTrue(any("escapes repository" in message for message in errors))


if __name__ == "__main__":
    unittest.main()
