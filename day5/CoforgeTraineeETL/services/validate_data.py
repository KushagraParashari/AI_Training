import pandas as pd
from config.logger import logger

def validate_data(df):
    df = df.copy()
    valid_id = df["trainee_id"].str.fullmatch(
        r"TR\d+",
        na=False
    )
    valid_name = (
        df["trainee_name"].notna() & df["trainee_name"].ne("") 
    )

    valid_email =df["email"].str.fullmatch(r"^[\w\.-]+@[\w\.-]+\.\w+$", na=False)
    valid_date= df["joining_date"].notna()
    valid_batch = df["batch"].isin(["B1", "B2"])
    valid_python = df["python_marks"].between(0,100)
    valid_sql = df["sql_marks"].between(0, 100)
    valid_fastapi = df["fastapi_marks"].between(0, 100)
    valid_unique_id = ~df["trainee_id"].duplicated(keep=False)
    valid_assignment = df["assignment_marks"].between(0, 100)
    valid_attendance = df["attendance"]. between(0, 100)
    valid_condition = (
        valid_id &
        valid_name &
        valid_email &
        valid_date &
        valid_batch &
        valid_python &
        valid_sql &
        valid_fastapi &
        valid_attendance &
        valid_assignment &
        valid_unique_id


    )
    valid_df = df[valid_condition].copy()
    rejected_df = df[~valid_condition].copy()
    rejected_df.to_csv("data/rejected_trainee.csv", index = False)
    print(valid_df)
    logger.info(f"valid record {len(valid_df)}")
    logger.warning(f"rejected records {len(rejected_df)}")
    return valid_df



