import yfinance as yf
import pandas as pd
import os

def fetch_stock_data(ticker, start, end):

    df = yf.download(ticker, start=start, end=end)

    os.makedirs("data/raw", exist_ok=True)

    file_path = f"data/raw/{ticker}_raw.csv"

    df.to_csv(file_path)

    print(f"Data saved to {file_path}")

    return df