import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "data" / "nexusops.db"


def business_copilot(question):
    question = question.lower().strip()

    with sqlite3.connect(DB) as conn:

        if any(p in question for p in ["top product", "best product", "most popular product", "highest selling product"]):
            result = conn.execute("""
                SELECT item_id, SUM(total_units)
                FROM sales_summary
                GROUP BY item_id
                ORDER BY SUM(total_units) DESC
                LIMIT 1
            """).fetchone()

            return (
                f"Top product by units sold: {result[0]}. "
                f"Total units: {result[1]:,}."
            )

        elif any(p in question for p in ["best store", "top store", "highest selling store"]):
            result = conn.execute("""
                SELECT store_id, SUM(total_units)
                FROM sales_summary
                GROUP BY store_id
                ORDER BY SUM(total_units) DESC
                LIMIT 1
            """).fetchone()

            return (
                f"Best store by units sold: {result[0]}. "
                f"Total units: {result[1]:,}."
            )

        elif "total sales" in question or "units sold" in question:
            result = conn.execute("""
                SELECT SUM(total_units)
                FROM sales_summary
            """).fetchone()

            return f"Total historical units sold: {result[0]:,}."
        elif any(p in question for p in ["best category", "top category", "most popular category"]):
            result = conn.execute("""
                SELECT cat_id, SUM(total_units)
                FROM sales_summary
                GROUP BY cat_id
                ORDER BY SUM(total_units) DESC
                LIMIT 1
            """).fetchone()

            return (
                f"Best category by volume: {result[0]}. "
                f"Units sold: {result[1]:,}."
            )

        elif "how many products" in question:
            result = conn.execute("""
                SELECT COUNT(DISTINCT item_id)
                FROM sales_summary
            """).fetchone()

            return f"Total unique products: {result[0]:,}."

        elif "how many stores" in question:
            result = conn.execute("""
                SELECT COUNT(DISTINCT store_id)
                FROM sales_summary
            """).fetchone()

            return f"Total stores: {result[0]}."

        elif "forecast" in question:
            import pandas as pd

            forecast = pd.read_csv(
                ROOT / "data" / "future_forecast.csv"
            )

            total = forecast["predicted_units"].sum()

            return (
                f"Predicted four-week demand: {total:,.0f} units "
                "for product FOODS_3_586 at store CA_3."
            )
        else:
            return "This question is not supported yet."


if __name__ == "__main__":
    print("NEXUSOPS AI - BUSINESS COPILOT")

    questions = [
        "What is the top product?",
        "Which is the best store?",
        "What are the total sales?"
    ]

    for question in questions:
        print("\nQuestion:", question)
        print("Answer:", business_copilot(question))