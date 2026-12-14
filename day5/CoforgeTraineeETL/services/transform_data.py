import pandas as pd
from config.logger import logger
import numpy as np
def transfrom_data(df):
    df = df.copy()
    subjects = ["python_marks", "sql_marks", "fastapi_marks"]
    df["total_marks"] = df[subjects].sum(axis=1)
    df["average_marks" ] = df[subjects].mean(axis=1).round(2)
    df["highest_marks"] = df[subjects].max(axis=1)
    df["lowest_marks"] = df[subjects].min(axis=1)

    df["result"] =np.where(df["lowest_marks"]>=40, "pass", "fail")

    df["overall_score"] = (
        df["average_marks"]*0.60 + df["attendance"]*0.20 + df["assignment_marks"]*0.20
    )
    df["overall_score"]= df["overall_score"].round(2)

    conditions =[
        df["overall_score"]>=90,
        df["overall_score"]>=80,
        df["overall_score"]>=70,
        df["overall_score"]>=60,
        df["overall_score"]>=50,
        df["overall_score"]>=40,

        
    ]

    grades = ["A","B", "C", "D", "E", "F"]
    df["grade"]=np.select(conditions, grades , default="F")
    performance_condition =[
        df["overall_score"]>=90, df["overall_score"]>=75, df["overall_score"]>=50 
    ]

    performance_values = [
        "excellent", "good", "average"
    ]

    df["perfromance"] = np.select(
        performance_condition,  performance_values, default="need improvement"
    )

    df["rank"]= df["overall_score"].rank(
        ascending= False, method = "dense"
    ).astype(int)
    df["joining_month"]= df["joining_date"].dt.month_name()
    df["email_domain"]= df["email"].str.split("@").str[1]
    df["employee_status"]=np.where((df["overall_score"]>=90) &
        (df["attendance"]>=85) &
        (df["result"]=="pass"), 
        "project ready", 
        "not ready"
    )

    df = df.sort_values(
        "overall_score", 
        ascending = True
    )
    df = df.reset_index(drop=False)
    logger.info("date transformation completed")
    return df




