import json
import urllib.request

def ask_ai(question):
    payload = {
        "model": "qwen2.5:3b",
        "prompt": question,
        "stream": False
    }

    request = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    with urllib.request.urlopen(request, timeout=180) as response:
        result = json.loads(response.read())

    return result["response"]


if __name__ == "__main__":
    print("NEXUSOPS AI - LOCAL AI ENGINE")

    answer = ask_ai(
        "Explain inventory optimization in three sentences."
    )

    print(answer)