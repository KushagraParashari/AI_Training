from sqlalchemy import create_engine, URL
from sqlalchemy.orm import (sessionmaker , declarative_base)
from dotenv import load_dotenv
import os

load_dotenv()
DB_PORT =int(os.getenv("DB_PORT") or "3306")
DB_HOST =os.getenv("DB_HOST")
DB_PASSWORD =os.getenv("DB_PASSWORD")
DB_NAME =os.getenv("DB_NAME")
DB_USER =os.getenv("DB_USER")

DATABASE_URL = URL.create(
    drivername = "mysql+pymysql",
    username = DB_USER,
    host = DB_HOST,
    port = DB_PORT,
    password = DB_PASSWORD,
    database = DB_NAME
)

engine = create_engine(
    DATABASE_URL
)

SessionLocal = sessionmaker(
    bind= engine,
    autocommit = False,
    autoflush = True
)

Base = declarative_base()
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


