from config.logger import logger

def explore_data(df):
    print("explore")
    print(df.describe())
    print("total null values")
    print(df.isna().sum())
    print("total duplicate")
    print(df.duplicated().sum())
    print("batch unique")
    print(df["batch"].unique())
    print("total unique")
    print(df["trainee_id"].nunique)
    logger.info("data exploration complete")






