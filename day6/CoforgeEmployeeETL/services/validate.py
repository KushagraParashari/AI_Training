import pandas as pd
import numpy as np

from config.logger import logger

def add_rejection_reason(df, condition, reason):
    condition = condition.fillna(False)
    df.loc[condition,"rejection_reason"]+=(reason + "; ")

def separate_records(df):
    valid_records = df[
        df["rejection_reason"] ==""
    ].copy()

    rejected_record = df[
        df["rejection_reason"] !=""
    ].copy()

    valid_records = valid_records.drop(
        columns=["rejection_reason"]
    )

    return valid_records, rejected_record


def reject_duplicates(df, columns, reason):
    valid_rows = df[
        df["rejection_reason"]==""
    ]

    duplicate_indexes = valid_rows[
        valid_rows.duplicated(
            subset=columns,
            keep="first"
        )
    ].index

    df.loc[
        duplicate_indexes,
        "rejection_reason"
    ]+=reason +"; "



def validate_department(df):
    df = df.copy()

    df["rejection_reason"] =""
    valid_id = df["department_id"].str.fullmatch(
        r"D\d{2}",
        na=False
    )

    add_rejection_reason( df, ~valid_id , "invalid departmnet id")

    add_rejection_reason(df, df["department_name"].isna(), "missing department name")

    add_rejection_reason(df, df["location"].isna(), "missing location")

    valid_budget = (
        df["department_budget"].notna() &
        np.isfinite(df["department_budget"]) &
        df["department_budget"].gt(0)
    )

    add_rejection_reason(df , ~valid_budget, "invalid departnment budget")

    add_rejection_reason(df, df["department_id"].duplicated(), "duplicate dartment id")
    return df

def validate_employees(df, departments):
    df= df.copy()

    df["rejection_reason"]=""

    valid_id = df["employee_id"].str.fullmatch(
        r"E\d{3}",
        na=False
    )

    add_rejection_reason(df ,~valid_id, "invalid employee id")

    valid_name = (
        df["employee_name"].notna() &
        df["employee_name"].ne("") 
    )

    add_rejection_reason(df, ~valid_name , "missing employee name")

    valid_gender = df["gender"].isin(["Male", "Female"])

    add_rejection_reason(df, ~valid_gender, "invalid gender")

    add_rejection_reason(df , df["joining_date"].isna(), "joining date is null")

    valid_experience = (
        df["experience"].notna() &
        np.isfinite(df["experience"] &
        df["experience"].ge(0))
    )

    add_rejection_reason(df, ~valid_experience, "invalid experience")

    valid_department_format = (
        df["department_id"].str.fullmatch(
            "D\d{2}",
            na = False
        )


    )

    add_rejection_reason(df , ~valid_department_format , "invalid departmnet id format")

    valid_department = df["department_id"].isin(departments["department_id"])

    add_rejection_reason(df, ~valid_department, "department does not exist or si invalid")

    reject_duplicates(df , ["employee_id"], "duplicate employee id")

    return separate_records(df)


def validate_salaries(df , employees):
    df = df.copy()

    df["rejection_reason"] = ""
    valid_id = df["salary"].str.fullmatch(
        r"S\d{3}",
        na= False
    )

    add_rejection_reason(df , ~valid_id , "invalid salary id")



