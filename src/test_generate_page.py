import unittest
from generate_page import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_extract_title(self):
        result = extract_title("# Hello!")
        self.assertEqual(result, "Hello!")

    def test_extract_title_whitespace(self):
        result = extract_title("#   Hello!   ")
        self.assertEqual(result, "Hello!")

    def test_extract_title_multiline(self):
        md = "## Subtitle\n\nSome text\n# Main Title\nMore text"
        result = extract_title(md)
        self.assertEqual(result, "Main Title")

    def test_extract_title_none(self):
        with self.assertRaises(ValueError):
            extract_title("## Not an h1\nJust a paragraph")


if __name__ == "__main__":
    unittest.main()