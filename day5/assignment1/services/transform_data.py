import pandas as pd
from config.logger import logger
import numpy as np
def transfrom_data(df):
    df = df.copy()

    df["outstanding"]=(df["maintenance_cost"]-df["paid_amount"]).round(2)

    df["payment_status"] = np.select(
        [
            df["outstanding"]==0,
            df["paid_amount"]==0,
            (df["paid_amount"]>0)
            & (df["outstanding"]>0)
        ],
        [
            "Paid",
            "Unpaid",
            "Partially Paid"
        ],
        default="Unknown"
    )


    df["resolution_hours"]=(
        (
            df["completion_datetime"] - df["request_datetime"]
        ).dt.total_seconds() / 3600
    ).round(2)


    df["request_year"] = (
        df["request_datetime"].dt.year
    )

    sla_mapping = {
        "High" :24,
        "Medium":48,
        "Low": 72
    }

    df["sla_hours"] = df["priority"].map(sla_mapping)


    df["sla_status"] = np.select([
        df["status"]!= "Complete",
        (
            (df["status"]=="Complete")
            & (df["resolution_hours"]>df["sla_hours"])
        ),
        (
            (df["status"] == "Completed")
            & (df["resolution_hours"] > df["sla_hours"])
        )
    ],
    [
        "Pending",
        "Within SLA",
        "SLA Breached"
    ],
    default ="Pending"
    )

    df.drop(
        columns=["sla_hours"],
        inplace = True
    )

    df["resident_satisfaction"]=np.select(
        [
            df["resident_rating"].isin([4,5]),
            df["resident_rating"].eq(3).fillna(False),
            df["resident_rating"].isin([1,2])
        ],
        [
            "Satisfied",
            "Neutral",
            "Dissatisfied"
        ],
        default="Not Rated"
    )

    df["processed_datetime"]=pd.Timestamp.now()


    logger.info("date transformation completed")
    return df




