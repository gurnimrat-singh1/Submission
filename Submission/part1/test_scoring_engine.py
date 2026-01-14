import unittest
from part1.scoring_engine import ScoringEngine


class TestScoringEngine(unittest.TestCase):

    def setUp(self):
        self.engine = ScoringEngine()

    def test_basic_scoring(self):
        predictions = [
            {"ticker": "A", "raw_score": 10, "confidence": 0.8, "sector": "tech"},
            {"ticker": "B", "raw_score": 20, "confidence": 0.9, "sector": "tech"},
        ]

        result = self.engine.process(predictions)
        self.assertEqual(len(result), 2)

    def test_confidence_filter(self):
        predictions = [
            {"ticker": "A", "raw_score": 10, "confidence": 0.2, "sector": "tech"}
        ]
        result = self.engine.process(predictions)
        self.assertTrue(result[0]["excluded"])

    def test_zero_stddev(self):
        predictions = [
            {"ticker": "A", "raw_score": 10, "confidence": 0.9, "sector": "tech"},
            {"ticker": "B", "raw_score": 10, "confidence": 0.9, "sector": "tech"},
        ]
        result = self.engine.process(predictions)
        self.assertEqual(result[0]["final_score"], 0.0)

    def test_invalid_input(self):
        with self.assertRaises(TypeError):
            self.engine.process("not a list")


if __name__ == "__main__":
    unittest.main()
