import logging
import os

LOG_DIR="logs"
os.makedirs(LOG_DIR, exist_ok=True)

logging.basicConfig(
    filename=f"{LOG_DIR}/health_monitor.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"   
)

logger=logging.getLogger()