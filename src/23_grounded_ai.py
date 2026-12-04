import sqlite3
from pathlib import Path
from importlib import import_module

ask_ai = import_module("22_local_ai").ask_ai

ROOT = Path(__file__).resolve().parents[1]


def get_business_context():
    with sqlite3.connect(ROOT / "data" / "nexusops.db") as conn:

        total = conn.execute(
            "SELECT SUM(total_units) FROM sales_summary"
        ).fetchone()[0]

        categories = conn.execute("""
            SELECT cat_id, SUM(total_units)
            FROM sales_summary
            GROUP BY cat_id
            ORDER BY SUM(total_units) DESC
        """).fetchall()

        stores = conn.execute("""
            SELECT store_id, SUM(total_units)
            FROM sales_summary
            GROUP BY store_id
            ORDER BY SUM(total_units) DESC
        """).fetchall()

    context = f"Total units sold: {total:,}\n"

    context += "\nCategory sales:\n"

    for category, units in categories:
        context += f"{category}: {units:,} units\n"

    context += "\nStore sales:\n"

    for store, units in stores:
        context += f"{store}: {units:,} units\n"

    return context


def grounded_answer(question):
    context = get_business_context()

    prompt = f"""
    You are NexusOps AI, a retail business analyst.

    Use only the business data below.
    Do not repeat numerical figures.
    Explain the business insights in simple language.
    Do not invent information.

    Business data:
    {context}

    Question:
    {question}
    """

    answer = ask_ai(prompt)

    return (
        "VERIFIED DATABASE FIGURES:\n"
        + context
        + "\nAI-GENERATED ANALYSIS (UNVERIFIED):\n"
        + answer
    )


if __name__ == "__main__":
    print("NEXUSOPS AI - GROUNDED BUSINESS COPILOT")

    print(grounded_answer(
        "Which category sells the most units and "
        "which store has the highest sales volume?"
    ))