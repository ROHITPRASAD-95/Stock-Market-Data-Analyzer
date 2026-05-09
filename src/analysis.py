import pandas as pd

def analyze_data(df):

    # Daily Returns
    df['Daily_Return'] = df['Close'].pct_change()

    # Moving Averages
    df['SMA20'] = df['Close'].rolling(window=20).mean()
    df['SMA50'] = df['Close'].rolling(window=50).mean()

    # Volatility
    volatility = df['Daily_Return'].std()

    # Highest and Lowest
    highest_price = df['High'].max()
    lowest_price = df['Low'].min()

    summary = {
        "volatility": volatility,
        "highest_price": highest_price,
        "lowest_price": lowest_price
    }

    return df, summary