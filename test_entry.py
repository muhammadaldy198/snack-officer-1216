import unittest

from main import LINE


class EntryTest(unittest.TestCase):
    def test_gate(self):
        self.assertTrue(1 <= len(LINE) <= 140)
        self.assertEqual(len(LINE.encode("utf-8")), len(LINE))
        self.assertNotIn("\n", LINE)

    def test_anchor_and_receipt(self):
        self.assertTrue(LINE.startswith("Sorry I'm late:"))
        self.assertIn("8:06", LINE)
        self.assertIn("six-year-old", LINE)

    def test_status_reversal_and_punch(self):
        self.assertIn("made me snack officer", LINE)
        self.assertTrue(LINE.endswith("couldn't resign until rescue came."))

    def test_live_delay(self):
        self.assertIn("lift stuck", LINE)


if __name__ == "__main__":
    unittest.main()
