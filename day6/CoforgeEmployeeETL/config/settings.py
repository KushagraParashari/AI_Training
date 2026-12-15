from pathlib import Path
import os
from dotenv import load_dotenv


load_dotenv()

DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_PASSWORD = os.getenv("DB_PASSWORD")

BASE_DIR =Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
CLEANED_DIR = BASE_DIR / "cleaned"
REJECTED_DIR = BASE_DIR / "rejected"
REPORTS_DIR = BASE_DIR / "reports"
LOG_DIR = BASE_DIR / "logs"


for folder in [
    DATA_DIR , OUTPUT_DIR, CLEANED_DIR, REJECTED_DIR, REPORTS_DIR, LOG_DIR
]:
    folder.mkdir(parents=True, exist_ok = True)


