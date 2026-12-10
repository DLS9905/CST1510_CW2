import requests
import pandas as pd
from pathlib import Path
DATA_PATH = Path(__file__).parent / "DATA" / "raw.csv" 
DATA_PATH.parent.mkdir(parents=True, exist_ok=True)  # Ensure the directory exists
URL = "https://disease.sh/v3/covid-19/countries"     
PARAMS = {}
RECORDS_KEY = None  
RENAME = {}
KEEP = ["country", "continent", "cases", "deaths", "population"]     # <- your columns
MUST_HAVE = ["cases", "continent"]

def get_data(url, params):
    response = requests.get(url, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        response.raise_for_status()
        return None

def make_table(data, records_key):
    if records_key:
        data = data[records_key]
    df = pd.DataFrame(data)
    return df

def tidy_data(df):
    df = df[KEEP]
    df = df.rename(columns=RENAME)
    df = df.dropna(subset=MUST_HAVE)
    return df

def save_data(df, path):
    df.to_csv(path, index=False)
    print(f"Data saved to {path}")
    print(f"{len(df)} records saved.")

if __name__ == "__main__":
    data = get_data(URL, PARAMS)
    print(type(data))
    df = make_table(data, RECORDS_KEY)
    df = tidy_data(df)
    save_data(df, DATA_PATH)
    print(df.head())