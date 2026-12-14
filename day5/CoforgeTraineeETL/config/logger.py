import logging
import os
os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    filename = "logs/app.log",
    level = logging.INFO,
    encoding = "utf-8",
    format = "%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)
