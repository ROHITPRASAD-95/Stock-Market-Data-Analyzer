import os

os.makedirs("reports", exist_ok=True)

def generate_report(ticker, df, summary):

    report = f"""
    STOCK MARKET ANALYSIS REPORT
    ============================

    Ticker: {ticker}

    Highest Price: {summary['highest_price']:.2f}

    Lowest Price: {summary['lowest_price']:.2f}

    Volatility: {summary['volatility']:.4f}

    Average Closing Price: {df['Close'].mean():.2f}

    Total Records: {len(df)}

    Analysis Completed Successfully.
    """

    with open("reports/final_report.txt", "w") as file:
        file.write(report)

    print(report)