import unittest
from evaluate import compare


class SentimentTest(unittest.TestCase):
    def setUp(self):
        self.rows = [{"text": ("growth " if i % 2 else "loss ") + str(i),
                      "timestamp": f"2025-01-{i+1:02}", "label": i % 2} for i in range(10)]

    def test_final_window(self):
        result = compare(self.rows[::-1])
        self.assertEqual(result["test"]["n"], 2)
        self.assertEqual(result["test"]["lexicon"], 1)

    def test_leakage(self):
        self.rows[-1]["text"] = self.rows[0]["text"]
        with self.assertRaises(ValueError):
            compare(self.rows)

    def test_timestamp_overlap(self):
        self.rows[8]["timestamp"] = self.rows[7]["timestamp"]
        with self.assertRaises(ValueError):
            compare(self.rows)
