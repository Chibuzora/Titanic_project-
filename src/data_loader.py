
import pandas as pd
from src.config import DATA_RAW_PATH, DATA_PROCESSED_PATH 

def load_data():
    df = pd.read_csv(DATA_RAW_PATH)
    return df

def load_clean_data():
    df = pd.read_csv(DATA_PROCESSED_PATH) 
    return df