import unittest
from split_nodes_delimiter import extract_markdown_links, extract_markdown_images




class TextExtractMDLinks(unittest.TestCase):
    def test_url(self):
        text = "[to boot dev](https://www.boot.dev)"
        result = extract_markdown_links(text)

        self.assertEqual(result, [("to boot dev", "https://www.boot.dev")])

    def text_image(self):
        text = "![alt text](https://www.boot.dev)"
        result = extract_markdown_images(text)

        self.assertEqual(result, [("alt text", "https://www.boot.dev")])
