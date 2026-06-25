import unittest

from string_utils import slugify, truncate


class TestSlugify(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_special_characters(self):
        self.assertEqual(slugify("Café & Bar!"), "caf-bar")

    def test_leading_trailing_spaces(self):
        self.assertEqual(slugify("  Spaces  "), "spaces")

    def test_empty_string(self):
        self.assertEqual(slugify(""), "")


class TestTruncate(unittest.TestCase):
    def test_no_truncation_needed(self):
        self.assertEqual(truncate("short", 10), "short")

    def test_truncation(self):
        self.assertEqual(truncate("this is a long sentence", 10), "this is a...")

    def test_empty_string(self):
        self.assertEqual(truncate("", 10), "")


if __name__ == "__main__":
    unittest.main()
