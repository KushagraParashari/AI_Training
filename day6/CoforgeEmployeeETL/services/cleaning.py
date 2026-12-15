import pandas as pd

from config.logger import logger

def clean_spaces(df):
    df = df.copy()
    for column in df.columns:
        df[column]=df[column].str.strip()
    df = df.replace("", pd.NA)
    return df

def clean_employee(df):
    logger.info("cleaning employee")
    df= clean_spaces(df)
    df["employee_id"]=(
        df["employee_id"].str.upper()
    )

    df["employee_name"]= df["employee_name"].str.title()
    df["department_id"]= df["department_id"].str.upper()
    df["gender"]=df["gender"].str.lower().replace({
        "m":"Male",
        "male":"Male",
        "f":"Female",
        "female":"Female"
    })

    df["joining_date"] = pd.to_datetime(
        df["joining_date"],
        errors = "coerce"
    )

    df["experience"]= pd.to_numeric(
        df["experience"], 
        errors = "coerce")

    return df

def clean_department(df):

    df["department_id"]= df["department_name"].str.upper()
    df["department_name"] = df["department_name"].str.title()
    df["location"] = df["location"].str.title()
    df["department_budget"] = pd.to_numeric(df["department_budget"], errors = "coerce")
    return df


def clean_salaries(df):
    df=clean_spaces(df)
    df["salary_id"]=df["salary_id"].str.upper()
    df["employee_id"]= df["employee_id"].str.upper()
    df["bonus"]=df["bonus"].fillna("0")
    df["deduction"]=df["deduction"].fillna("0")
    numeric_columns = [
        "basic_salary",
        "bonus",
        "deduction",
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors = "coerce"
        )

    df["salary_date"] = pd.to_datetime(
        df["salary_date"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )
    return df

