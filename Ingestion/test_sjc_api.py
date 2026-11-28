
import requests
from datetime import datetime, timezone

url = "https://giavang.now/api/prices?type=SJL1L10"

# gui http get request
response = None

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = response.json()

    gold_data = {
        "name": data["name"],
        "buy": data["buy"],
        "sell": data["sell"],
        "timestamp": data["timestamp"],
        "source_datetime": datetime.fromtimestamp(
            data["timestamp"], timezone.utc
        ),
        "ingested_at": datetime.now(timezone.utc)
    }

    # Calculate data latency
    gold_data["latency_seconds"] = (
        gold_data["ingested_at"] - gold_data["source_datetime"]
    ).total_seconds()

    print(gold_data)
    print(type(data["buy"]))
    print(type(data["name"]))
    print(type(data["sell"]))
    print(type(data["timestamp"]))
    print(response.status_code)

except requests.exceptions.RequestException as error:
    print("API request failed:", error)

    if response is not None:
        if response.status_code == 500:
            print("Lỗi phía server.")

        elif response.status_code == 404:
            print("Không tìm thấy endpoint.")
