import unittest
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestAnalytics(unittest.TestCase):

    def setUp(self):
        self.conn = sqlite3.connect(
            ROOT / "data" / "nexusops.db"
        )

    def test_top_category(self):
        result = self.conn.execute("""
            SELECT cat_id, SUM(total_units)
            FROM sales_summary
            GROUP BY cat_id
            ORDER BY SUM(total_units) DESC
            LIMIT 1
        """).fetchone()

        self.assertEqual(result, ("FOODS", 45922427))

    def test_top_store(self):
        result = self.conn.execute("""
            SELECT store_id, SUM(total_units)
            FROM sales_summary
            GROUP BY store_id
            ORDER BY SUM(total_units) DESC
            LIMIT 1
        """).fetchone()

        self.assertEqual(result, ("CA_3", 11363540))

    def test_top_product(self):
        result = self.conn.execute("""
            SELECT item_id, SUM(total_units)
            FROM sales_summary
            GROUP BY item_id
            ORDER BY SUM(total_units) DESC
            LIMIT 1
        """).fetchone()

        self.assertEqual(result, ("FOODS_3_090", 1017916))

    def tearDown(self):
        self.conn.close()


if __name__ == "__main__":
    unittest.main()