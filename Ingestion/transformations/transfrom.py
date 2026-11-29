from datetime import datetime, timezone
def transform_gold(data):
    # convert datetime
    source_datetime= datetime.fromtimestamp(
                data["timestamp"], timezone.utc)
    # 2. Record ingestion time
    ingested_at = datetime.now(timezone.utc)
    gold_data = {
        "name": data["name"],
        "buy": data["buy"],
        "sell": data["sell"],
        "timestamp": data["timestamp"],
        "source_datetime": source_datetime,
        "ingested_at": ingested_at
    }
    # 4. Calculate data latency
    gold_data["latency_seconds"] = (
        ingested_at - source_datetime
    ).total_seconds()

    return gold_data

            