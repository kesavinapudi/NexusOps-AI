from mcp.server.fastmcp import FastMCP
from api.ai_tools import execute_tool

mcp = FastMCP("NexusOps AI")


@mcp.tool()
def sales_summary() -> dict:
    """Retrieve overall retail sales and product totals."""
    return execute_tool("get_sales_summary")


@mcp.tool()
def store_performance() -> list:
    """Retrieve sales performance across all stores."""
    return execute_tool("get_store_performance")


@mcp.tool()
def top_store() -> dict:
    """Identify the store with the highest sales volume."""
    return execute_tool("get_top_store")


if __name__ == "__main__":
    mcp.run(transport="stdio")