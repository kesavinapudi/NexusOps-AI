import os
import json
import urllib.request

from api.ai_tools import execute_tool


def ask_model(prompt):
    payload = {
        "model": "qwen2.5:3b",
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0}
    }

    request = urllib.request.Request(
        os.getenv(
            "OLLAMA_URL",
            "http://localhost:11434/api/generate"
        ),
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    with urllib.request.urlopen(request, timeout=180) as response:
        return json.loads(response.read())["response"]


def run_agent(question):
    prompt = f"""
    Select exactly one tool for the user's question.

    Available tools:
    get_sales_summary - overall sales and product totals
    get_store_performance - sales across all stores
    get_top_store - highest-selling store
    unsupported - questions outside these capabilities

    Return only the tool name.

    Question: {question}
    """

    tool_name = ask_model(prompt).strip()

    if tool_name not in {
        "get_sales_summary",
        "get_store_performance",
        "get_top_store"
    }:
        return {
            "status": "unsupported",
            "message": "No supported tool selected."
        }

    data = execute_tool(tool_name)

    return {
        "question": question,
        "tool_used": tool_name,
        "verified_data": data
    }


if __name__ == "__main__":
    result = run_agent(
        "Which store has the highest sales volume?"
    )
    print(json.dumps(result, indent=2))