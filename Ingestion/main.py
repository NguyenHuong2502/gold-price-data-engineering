from Ingestion.sources.sjc import fetch_data
from Ingestion.utils.validators import validate_sjc_data
from Ingestion.transformations.transfrom import transform_gold
from database.gold_repository import insert_gold_price
from logs.logger import logger

url = "https://giavang.now/api/prices?type=SJL1L10"

logger.info("SJC pipeline started")

try:
    # 1. Extract
    raw_data = fetch_data(url)
    logger.info("Extract SJC data successful")

    # 2. Validate
    validated_data = validate_sjc_data(raw_data)
    logger.info("Validate SJC data successful")

    # 3. Transform
    transformed_data = transform_gold(validated_data)
    logger.info("Transform SJC data successful")

    # 4. Load
    insert_gold_price(transformed_data)
    logger.info("Load SJC data to PostgreSQL successful")

    logger.info("SJC pipeline completed")

except Exception:
    logger.exception("SJC pipeline failed")
    raise
