import unittest
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestDatabase(unittest.TestCase):

    def setUp(self):
        self.conn = sqlite3.connect(
            ROOT / "data" / "nexusops.db"
        )

    def test_sales_records(self):
        result = self.conn.execute(
            "SELECT COUNT(*) FROM sales_summary"
        ).fetchone()[0]

        self.assertEqual(result, 30490)

    def test_total_units(self):
        result = self.conn.execute(
            "SELECT SUM(total_units) FROM sales_summary"
        ).fetchone()[0]

        self.assertEqual(result, 66927173)

    def test_store_count(self):
        result = self.conn.execute(
            "SELECT COUNT(DISTINCT store_id) FROM sales_summary"
        ).fetchone()[0]

        self.assertEqual(result, 10)

    def test_product_count(self):
        result = self.conn.execute(
            "SELECT COUNT(DISTINCT item_id) FROM sales_summary"
        ).fetchone()[0]

        self.assertEqual(result, 3049)

    def tearDown(self):
        self.conn.close()


if __name__ == "__main__":
    unittest.main()