import pytest

from api.ai_tools import execute_tool
from api.ai_agent import run_agent


def test_top_store():
    result = execute_tool("get_top_store")
    assert result["store_id"] == "CA_3"
    assert result["total_units_sold"] == 11363540


def test_sales_summary():
    result = execute_tool("get_sales_summary")
    assert result["total_products"] == 3049
    assert result["total_stores"] == 10


def test_unauthorized_tool():
    with pytest.raises(ValueError):
        execute_tool("delete_database")


def test_agent_tool_selection(monkeypatch):
    monkeypatch.setattr(
        "api.ai_agent.ask_model",
        lambda prompt: "get_top_store"
    )

    result = run_agent("Which store sells the most?")
    assert result["tool_used"] == "get_top_store"
    assert result["verified_data"]["store_id"] == "CA_3"


def test_agent_rejects_invalid_tool(monkeypatch):
    monkeypatch.setattr(
        "api.ai_agent.ask_model",
        lambda prompt: "delete_database"
    )

    result = run_agent("Delete the database")
    assert result["status"] == "unsupported"