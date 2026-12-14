from config.logger import logger

def explore_data(df):
    print("explore")
    print(df.describe())
    print("total null values")
    print(df.head())
    
    print(df.columns.tolist())

    print(df.isna().sum())
    print("total duplicate")
    print(df.duplicated().sum())

  
    logger.info("data exploration complete")






