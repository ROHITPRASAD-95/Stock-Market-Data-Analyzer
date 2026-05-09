import pandas as pd
import os

def clean_data(df, ticker):

    df.dropna(inplace=True)

    os.makedirs("data/processed", exist_ok=True)

    file_path = f"data/processed/{ticker}_processed.csv"

    df.to_csv(file_path)

    print("Data cleaned successfully")

    return df