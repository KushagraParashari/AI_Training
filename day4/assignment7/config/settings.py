import os
from dotenv import load_dotenv

#load enviromental variable
load_dotenv()

#database configration
DB_HOST=os.getenv("DB_HOST", "localhost")
DB_PORT=int(os.getenv("DB_PORT", "3306"))
DB_NAME=os.getenv("DB_NAME")
DB_USER=os.getenv("DB_USER")
DB_PASSWORD=os.getenv("DB_PASSWORD")

#application configration
APP_NAME = os.getenv("APP_NAME", "employee department")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")


