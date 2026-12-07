from unittest import TestCase


class AllSubtestsTest(TestCase):
    """Every test uses subTest: the whole file drops out of the run."""

    def test_one(self):
        for value in (1, 2, 3):
            with self.subTest(value=value):
                self.assertGreater(value, 0)

    def test_two(self):
        for name in ("a", "b"):
            with self.subTest(name=name):
                self.assertTrue(name)

    def test_three(self):
        with self.subTest("first"):
            self.assertEqual(1, 1)
        with self.subTest("second"):
            self.assertEqual(2, 2)
