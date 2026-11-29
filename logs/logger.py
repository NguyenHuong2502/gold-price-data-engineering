
import logging
import os

# Create logs directory if it does not exist
os.makedirs("logs", exist_ok=True)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("logs/gold_price.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("gold_price")
