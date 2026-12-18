from api.main import sales_summary, sales_by_store


def get_sales_summary():
    return sales_summary()


def get_store_performance():
    return sales_by_store()


def get_top_store():
    stores = sales_by_store()
    return stores[0] if stores else {}


TOOLS = {
    "get_sales_summary": get_sales_summary,
    "get_store_performance": get_store_performance,
    "get_top_store": get_top_store,
}


def execute_tool(tool_name):
    if tool_name not in TOOLS:
        raise ValueError("Unauthorized tool")

    return TOOLS[tool_name]()