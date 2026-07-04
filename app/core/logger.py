import logging
import os
from datetime import datetime
from app.config.settings import LOG_FOLDER

os.makedirs(LOG_FOLDER, exist_ok=True)

log_file = f"{LOG_FOLDER}/scanner_{datetime.now():%Y%m%d}.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("NSESentinel")
