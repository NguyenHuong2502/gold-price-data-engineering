
import requests
from datetime import datetime, timezone

url = "https://giavang.now/api/prices?type=SJL1L10"

# ham gọi API
def fetch_data(url):
    # gui http get request
    response = None
try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = response.json()      
    if not data["success"] : 
        print("API fetch data Failed")
        raise ValueError ("API don't fetch data")
    else:
        print("API fetch data sucessfully")
    if (data["buy"] is None or not isinstance(data["buy"],int) or data["buy"] <= 0) or (data["sell"] is None or not isinstance(data["sell"],int) or data["sell"]<= 0):
        print("Invalid buy value")
        raise ValueError ("Invalid buy or sell value")
    else:
        print("valid buy value")

    if data["name"] is None or not isinstance(data["name"], str) or data["name"].strip() == "":
        print("invalid name type")
        raise ValueError ("Invaled name")
    else:
        print("valid name typpe")
    if data["timestamp"] is None or not isinstance(data["timestamp"], int) or data["timestamp"] <= 0:
        print("Invalid timestamp")
        raise ValueError ("Invaled timestamp")
    else : 
        print("valid timestamp")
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
