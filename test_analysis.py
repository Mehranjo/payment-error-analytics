import unittest
from analyze import summarize, sample


class Analysis(unittest.TestCase):
    def test_denominators(self):
        self.assertIn(("Atlas", "Refund", "Unknown", 2, 100, 2, 20), summarize(sample()))

    def test_success_only(self):
        self.assertEqual(summarize([("A", "B", 1, None)]), [])
