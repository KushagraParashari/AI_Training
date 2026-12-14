from config.logger import logger
import pandas as pd

def clean_data(df):
    df = df.copy()
    df = df.dropna(how="all")
    df.columns = df.columns.str.strip().str.lower()
    df["trainee_id"] = df["trainee_id"].str.strip()
    df["trainee_id"]= df["trainee_id"].str.upper()
    df["trainee_name"] = df["trainee_name"].str.strip()
    df["trainee_name"] = df["trainee_name"].str.title()
    df["email"] = df["email"].str.lower()
    df["city"] = df["city"].fillna("unknown").str.title()

    df["batch"] = df["batch"].str.strip().str.upper()
    df["joining_date"] = pd.to_datetime(df["joining_date"], format="mixed", dayfirst=True, errors="coerce")
    numeric_columns = [
        "python_marks",
        "sql_marks",
        "fastapi_marks",
        "attendance",
        "assignment_marks"
    ]

    for column in numeric_columns:
        
        df[column] = pd.to_numeric(
            df[column],
            errors = "coerce"
        )
        

    duplicate_count = df.duplicated().sum()
    df = df.drop_duplicates()
    df = df.reset_index(drop=True)

    
    logger.info(f"removed {duplicate_count} duplictes")
    logger.info(f"data cleaning complete")
    return df
