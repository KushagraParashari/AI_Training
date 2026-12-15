import logging
from config.settings import LOG_DIR

logging.basicConfig(
    level = logging.INFO,
    format = "%(asctime)s - %(leveltime)s - %(message)s",
    handlers = [
        logging.FileHandler(
            LOG_DIR / "etl.log",
            encoding="utf-8"
        ),
        logging.StreamHandler()
    ],
    


)
logger = logging.getLogger("EmployeeETL")
