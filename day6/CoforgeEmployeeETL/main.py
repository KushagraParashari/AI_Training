from services.extract import extract_data
from services.explore import explore_data

employees_df, departments_df , salaries_df = extract_data()
explore_data("employees", employees_df)
explore_data("departments_df", departments_df)
explore_data("salaries", salaries_df)

