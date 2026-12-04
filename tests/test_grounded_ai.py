import unittest
import sys
import importlib
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT / "src"))

ai = importlib.import_module("23_grounded_ai")


class TestGroundedAI(unittest.TestCase):

    def test_total_units(self):
        context = ai.get_business_context()
        self.assertIn("66,927,173", context)

    def test_category_data(self):
        context = ai.get_business_context()
        self.assertIn("FOODS: 45,922,427", context)

    def test_store_data(self):
        context = ai.get_business_context()
        self.assertIn("CA_3: 11,363,540", context)

    def test_grounded_response(self):
        with patch.object(
            ai, "ask_ai", return_value="FOODS leads sales."
        ) as mock_ai:

            answer = ai.grounded_answer(
                "Which category sells the most?"
            )

            self.assertIn("VERIFIED DATABASE FIGURES", answer)
            self.assertIn("45,922,427", answer)
            self.assertIn("AI-GENERATED ANALYSIS", answer)

            prompt = mock_ai.call_args.args[0]
            self.assertIn("45,922,427", prompt)


if __name__ == "__main__":
    unittest.main()