import pandas as pd
from config.settings import DATA_DIR
from config.logger import logger

def extract_data():
    logger.info("data extraction started")

    employees = pd.read_csv(DATA_DIR / "employees.csv", dtype="string")
    departments = pd.read_csv(DATA_DIR / "departments.csv", dtype="string")
    salaries = pd.read_csv(DATA_DIR / "salaries.csv" , dtype="string")
    logger.info(f"employee extracted : {len(employees)}")
    logger.info(f"department extracted : {len(departments)}")
    logger.info(f"salary extarcted: {len(salaries)}")


    return employees , departments , salaries

