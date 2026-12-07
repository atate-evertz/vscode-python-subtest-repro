from unittest import TestCase


class PlainTest(TestCase):
    """No subTest: these should always be run."""

    def test_one(self):
        self.assertTrue(True)

    def test_two(self):
        self.assertEqual("a".upper(), "A")

    def test_three(self):
        self.assertIsNone(None)
