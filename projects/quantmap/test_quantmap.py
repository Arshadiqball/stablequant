import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import quantmap

class QuantMapTests(unittest.TestCase):
    def test_returns_first_divergence(self):
        self.assertEqual(
            quantmap.diverge([("f16", "yes"), ("q8", "yes"), ("q4", "no")]),
            "q4",
        )

    def test_none_when_answers_match(self):
        self.assertIsNone(quantmap.diverge([("f16", "yes"), ("q4", "yes")]))

    def test_single_level_rejected(self):
        with self.assertRaises(ValueError):
            quantmap.diverge([("f16", "yes")])

    def test_duplicate_level_rejected(self):
        with self.assertRaises(ValueError):
            quantmap.diverge([("q4", "yes"), ("q4", "no")])

if __name__ == "__main__":
    unittest.main()
