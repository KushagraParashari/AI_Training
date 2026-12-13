from sqlalchemy import create_engine, URL
from sqlalchemy.orm import ( sessionmaker, declarative_base)

from config.settings import (
    DB_HOST,
    DB_PORT,
    DB_PASSWORD,
    DB_NAME,
    DB_USER

)

DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username = DB_USER,
    host= DB_HOST,
    port= DB_PORT,
    password= DB_PASSWORD,
    database= DB_NAME

)

#create engine through database url
engine = create_engine(
    DATABASE_URL
)
#create declarative session
SessionLocal = sessionmaker(
    bind = engine,
    autocommit=False,
    autoflush = True
)


#base clas for models
Base = declarative_base()

#provide database session
def get_db():
    db= SessionLocal()
    try:
        yield db
    finally:
        db.close()


