import pandas as pd
from config.logger import logger
from config.database import engine

def load_data(df):
    df.to_sql(
        name="trainee_performance",
        con=engine,
        if_exists = "replace",
        index = False,
        chunks = 100
    )


