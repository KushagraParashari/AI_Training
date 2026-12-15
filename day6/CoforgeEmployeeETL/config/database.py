from sqlalchemy import create_engine, URL
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker
from config.settings import (
    DB_PORT,
    DB_HOST,
    DB_NAME,
    DB_PASSWORD,
    DB_USER
)
from dotenv import load_dotenv
import os

DATABASE_URL = URL.create(
    drivername ="mysql_pymysql",
    username=DB_USER,
    host=DB_HOST,
    port=DB_PORT,
    database = DB_NAME,
    password = DB_PASSWORD
)

engine = create_engine(
    DATABASE_URL
)

base = declarative_base

SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush = True
)

def get_db():
    db = SessionLocal()
    try:
        yield db

    finally:
        db.colse()

