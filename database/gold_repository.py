
from database.connection import get_connection


def insert_gold_price(data):
    conn = get_connection()

    try:
        cur = conn.cursor()

        query = """
            INSERT INTO gold_prices (
                name,
                buy,
                sell,
                source_timestamp,
                source_datetime,
                ingested_at,
                latency_seconds
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            data["name"],
            data["buy"],
            data["sell"],
            data["timestamp"],
            data["source_datetime"],
            data["ingested_at"],
            data["latency_seconds"]
        )

        cur.execute(query, values)
        conn.commit()

        print("Gold price inserted successfully")

    except Exception:
        conn.rollback()
        raise

    finally:
        cur.close()
        conn.close()
