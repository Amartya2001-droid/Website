from html.parser import HTMLParser
from pathlib import Path
import unittest


class Tags(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.tags = []
        self.feed(Path(path).read_text())

    def handle_starttag(self, tag, attributes):
        self.tags.append((tag, dict(attributes)))


class SecurityChecks(unittest.TestCase):
    def test_no_unexpected_forms_or_opener(self):
        for path in Path(".").glob("*.html"):
            with self.subTest(path=path):
                tags = Tags(path).tags
                self.assertFalse(any(t == "form" for t, a in tags))
                self.assertTrue(all("noopener" in a.get("rel", "") for t, a in tags
                                    if a.get("target") == "_blank"))
        headers = Path("_headers").read_text()
        self.assertIn("form-action 'none'", headers)
        self.assertIn("frame-ancestors 'none'", headers)


if __name__ == "__main__":
    unittest.main()
