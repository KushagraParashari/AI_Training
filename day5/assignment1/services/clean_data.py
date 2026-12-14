from config.logger import logger
import pandas as pd
import re
import numpy as np

def clean_data(df):
    df = df.copy()
    df = df.dropna(how="all")
    df.columns = (df.columns.str.strip().str.lower().str.replace(r"[^a-z0-9]+","_", regex=True).str.strip("_"))

    df = df.drop_duplicates().copy()
    for col in df.select_dtypes(include=["object", "string"]).columns:

            df[col] = df[col].apply(
                lambda x: re.sub(r"\s+", " ", x).strip()
                if isinstance(x, str) else x
            )

    df["request_id"] = (
            df["request_id"]
            .astype("string")
            .str.strip()
        )


    df["resident_name"] = (
            df["resident_name"]
            .astype("string")
            .str.replace(r"[^a-zA-Z\s]", "", regex=True)
            .str.replace(r"\s+", " ", regex=True)
            .str.strip()
            .str.title()
            .replace("", pd.NA)
            .fillna("Unknown Resident")
        )

    df["tower"] = (
            df["tower"]
            .astype("string")
            .str.upper()
            .str.replace(r"^TOWER\s*", "", regex=True)
            .str.strip()
        )

    df["flat_number"] = (
            df["flat_number"]
            .astype("string")
            .str.strip()
            .str.upper()
        )

    df["flat_number"] = (
            df["flat_number"]
            .astype("string")
            .str.strip()
            .str.upper()
        )

    email_pattern = (
            r"[A-Za-z0-9._%+-]+@"
            r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
        )

    valid_email = (
            df["email"]
            .str.fullmatch(email_pattern)
            .fillna(False)
        )

    df.loc[~valid_email, "email"] = pd.NA


    df["mobile"] = (
            df["mobile"]
            .astype("string")
            .str.replace(r"\D", "", regex=True)
            .str.replace(r"^91(?=\d{10}$)", "", regex=True)
        )


    valid_mobile = (
            df["mobile"]
            .str.fullmatch(r"\d{10}")
            .fillna(False)
        )

    df.loc[~valid_mobile, "mobile"] = pd.NA

    category_mapping = {
            "plumbing": "Plumbing",
            "plumb": "Plumbing",
            "electricity": "Electrical",
            "electrical": "Electrical",
            "security": "Security",
            "housekeeping": "Housekeeping",
            "elevator": "Elevator",
            "water supply": "Water Supply"
        }

    
    df["maintenance_category"] = (
            df["maintenance_category"]
            .astype("string")
            .str.lower()
            .str.replace("-", " ", regex=False)
            .str.replace("_", " ", regex=False)
            .str.replace(r"\s+", " ", regex=True)
            .map(category_mapping)
        )



    priority_mapping = {
            "high": "High",
            "urgent": "High",
            "medium": "Medium",
            "low": "Low"
        }

    missing_priority = df["priority"].isna()

    df["priority"] = (
            df["priority"]
            .astype("string")
            .str.lower()
            .map(priority_mapping)
        )


    df.loc[missing_priority, "priority"] = "Medium"

    status_mapping = {
            "open": "Open",
            "pending": "Open",
            "in progress": "In Progress",
            "in-progress": "In Progress",
            "completed": "Completed",
            "closed": "Completed"
        }


    df["status"] = (
            df["status"]
            .astype("string")
            .str.lower()
            .map(status_mapping)
        )


    monetary_columns = [
            "maintenance_cost",
            "paid_amount"
        ]

    for column in monetary_columns:

            df[column] = (
                df[column]
                .astype("string")
                .str.replace(r"[₹$,\s]", "", regex=True)
            )

            df[column] = pd.to_numeric(
                df[column],
                errors="coerce"
            )

    df["paid_amount"] = df["paid_amount"].fillna(0)

    datetime_columns = [
            "request_datetime",
            "completion_datetime"
        ]


    for column in datetime_columns:

            df[column] = pd.to_datetime(
                df[column],
                errors="coerce",
                format="mixed",
                dayfirst=True
            )

    df["resident_rating"] = (
            df["resident_rating"]
            .astype("string")
            .str.replace(
                r"(?i)^rating\s*:\s*",
                "",
                regex=True
            )
            .str.strip()
        )

    df["resident_rating"] = pd.to_numeric(
            df["resident_rating"],
            errors="coerce"
        )


    invalid_rating = (
            df["resident_rating"].notna()
            & (
                (df["resident_rating"] < 1)
                | (df["resident_rating"] > 5)
                | (df["resident_rating"] % 1 != 0)
            )
        )


    df.loc[invalid_rating, "resident_rating"] = np.nan



    logger.info(f"removed  duplictes")
    logger.info(f"data cleaning complete")
    return df
