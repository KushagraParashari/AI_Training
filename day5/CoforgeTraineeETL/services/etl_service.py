import pandas as pd
import numpy as np
from config.database import engine
from config.logger import logger
from services.extract_data import extract_data
file_path = "D:/ai training/day5/CoforgeTraineeETL/data/trainee.csv"
raw_data = extract_data(file_path)

