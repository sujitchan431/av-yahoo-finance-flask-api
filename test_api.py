"""Smoke tests for the Flask API. Run while app.py is serving on :5000."""
import json
import urllib.request


BASE = "http://localhost:5000"


def get(path: str):
    with urllib.request.urlopen(f"{BASE}{path}") as r:
        return json.loads(r.read())


def post(path: str, body: dict):
    req = urllib.request.Request(
        f"{BASE}{path}",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read())


if __name__ == "__main__":
    print("1. Company info:")
    print(json.dumps(get("/api/company/AAPL"), indent=2)[:600], "\n")

    print("2. Stock data:")
    print(json.dumps(get("/api/stock/AAPL"), indent=2)[:600], "\n")

    print("3. Historical:")
    h = post("/api/historical", {
        "symbol": "AAPL",
        "start_date": "2024-01-01",
        "end_date": "2024-02-01",
    })
    print(f"count={h['data']['count']}, first={h['data']['records'][0]}\n")

    print("4. Analyze:")
    print(json.dumps(post("/api/analyze", {
        "symbol": "AAPL",
        "start_date": "2023-01-01",
        "end_date": "2024-12-31",
    }), indent=2))
