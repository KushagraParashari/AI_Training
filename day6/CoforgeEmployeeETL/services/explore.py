from config.logger import logger
def explore_data(dataset_name, df):

    logger.info(
        f"exploring data: {dataset_name}"
    )

    print("dataset", dataset_name)

    print(df.head())
    print(df.shape)
    print(df.info())

    print(df.isnull().sum())
    print(df.describe())
    print(df.dtypes)
    for column in df.columns:
        print(df[column].unique)
  
    print(df.nunique())
    print(df.duplicated())


