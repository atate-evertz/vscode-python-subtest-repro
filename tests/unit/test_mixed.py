from unittest import TestCase


class MixedTest(TestCase):
    """Only the two subTest tests drop out; the plain ones keep running."""

    def test_plain_one(self):
        self.assertEqual(1 + 1, 2)

    def test_plain_two(self):
        self.assertIn("a", "abc")

    def test_with_subtests_one(self):
        for value in (10, 20):
            with self.subTest(value=value):
                self.assertEqual(value % 10, 0)

    def test_with_subtests_two(self):
        for word in ("x", "y"):
            with self.subTest(word=word):
                self.assertEqual(len(word), 1)
