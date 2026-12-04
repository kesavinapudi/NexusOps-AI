import unittest
import sys
import importlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT / "src"))

copilot = importlib.import_module(
    "21_business_copilot"
)


class TestCopilot(unittest.TestCase):

    def test_top_product(self):
        answer = copilot.business_copilot(
            "What is the top product?"
        )
        self.assertIn("FOODS_3_090", answer)

    def test_best_store(self):
        answer = copilot.business_copilot(
            "Which is the best store?"
        )
        self.assertIn("CA_3", answer)

    def test_best_category(self):
        answer = copilot.business_copilot(
            "Which is the best category?"
        )
        self.assertIn("FOODS", answer)

    def test_alternative_question(self):
        answer = copilot.business_copilot(
            "Which is the most popular product?"
        )
        self.assertIn("FOODS_3_090", answer)


if __name__ == "__main__":
    unittest.main()