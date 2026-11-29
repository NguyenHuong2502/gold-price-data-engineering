
def validate_sjc_data(data):

    # 1. Check API success
    if not data.get("success"):
        raise ValueError("API fetch failed")

    # 2. Validate BUY and SELL
    if (
        data.get("buy") is None
        or type(data["buy"]) is not int
        or data["buy"] <= 0
        or data.get("sell") is None
        or type(data["sell"]) is not int
        or data["sell"] <= 0
    ):
        raise ValueError("Invalid buy or sell price")

    # 3. Validate NAME
    if (
        not isinstance(data.get("name"), str)
        or data["name"].strip() == ""
    ):
        raise ValueError("Invalid gold name")

    # 4. Validate TIMESTAMP
    if (
        data.get("timestamp") is None
        or type(data["timestamp"]) is not int
        or data["timestamp"] <= 0
    ):
        raise ValueError("Invalid timestamp")

    print("SJC data validation successful")

    return data

    