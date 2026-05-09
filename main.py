from src.data_loader import fetch_stock_data
from src.cleaner import clean_data
from src.analysis import analyze_data
from src.visualization import generate_charts
from src.report_generator import generate_report

# User Input
ticker = "AAPL"

start_date = "2020-01-01"
end_date = "2025-01-01"

print("\nFetching Stock Data...\n")

# Fetch
df = fetch_stock_data(ticker, start_date, end_date)

# Clean
df = clean_data(df, ticker)

# Analyze
df, summary = analyze_data(df)

# Generate Charts
generate_charts(df, ticker)

# Generate Report
generate_report(ticker, df, summary)

print("\nProject Executed Successfully!")