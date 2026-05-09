import matplotlib.pyplot as plt
import os

os.makedirs("outputs/charts", exist_ok=True)

def generate_charts(df, ticker):

    plt.style.use("ggplot")

    # Closing Price Chart
    plt.figure(figsize=(12,6))
    plt.plot(df.index, df['Close'])

    plt.title(f"{ticker} Closing Price")
    plt.xlabel("Date")
    plt.ylabel("Price")

    plt.savefig("outputs/charts/closing_price.png")

    plt.close()

    # Moving Average Chart
    plt.figure(figsize=(12,6))

    plt.plot(df.index, df['Close'], label="Close")
    plt.plot(df.index, df['SMA20'], label="SMA20")
    plt.plot(df.index, df['SMA50'], label="SMA50")

    plt.legend()

    plt.title("Moving Average Analysis")

    plt.savefig("outputs/charts/moving_average.png")

    plt.close()

    # Daily Return Histogram
    plt.figure(figsize=(10,5))

    df['Daily_Return'].hist(bins=50)

    plt.title("Daily Return Distribution")

    plt.savefig("outputs/charts/daily_returns.png")

    plt.close()

    print("Charts generated successfully")