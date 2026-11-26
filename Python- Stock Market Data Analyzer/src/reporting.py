
import os
import pandas as pd
from datetime import datetime

# Project paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_FILE = os.path.join(
    BASE_DIR, "data", "processed", "TCS_NS_indicators.csv"
)

ALERT_FILE = os.path.join(
    BASE_DIR, "outputs", "reports", "stock_alerts.csv"
)

OUTPUT_DIR = os.path.join(BASE_DIR, "outputs", "reports")
REPORT_FILE = os.path.join(OUTPUT_DIR, "TCS_NS_market_report.txt")


def generate_report():

    # Check whether stock data exists
    if not os.path.exists(DATA_FILE):
        print("Stock indicator data not found:", DATA_FILE)
        return

    df = pd.read_csv(DATA_FILE)

    if df.empty:
        print("No stock data available.")
        return

    # Convert important columns to numeric values
    for column in ["Close", "SMA_20", "SMA_50", "RSI", "MACD"]:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")

    # Remove rows without closing prices
    df = df.dropna(subset=["Close"])

    if df.empty:
        print("No valid closing prices found.")
        return

    latest = df.iloc[-1]

    first_price = df.iloc[0]["Close"]
    latest_price = latest["Close"]

    highest_price = df["Close"].max()
    lowest_price = df["Close"].min()

    if first_price != 0:
        price_change = ((latest_price - first_price) / first_price) * 100
    else:
        price_change = 0

    # Build report
    report = []

    report.append("=" * 55)
    report.append("       STOCK MARKET ANALYSIS REPORT")
    report.append("=" * 55)

    report.append("\nStock: TCS.NS")
    report.append(
        "Report Generated: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )
    report.append("Data Period: " + str(df.iloc[0]["Date"]) + " to " + str(latest["Date"]))

    report.append("\n" + "-" * 55)
    report.append("PRICE SUMMARY")
    report.append("-" * 55)

    report.append(f"Latest Closing Price: {latest_price:.2f}")
    report.append(f"Highest Closing Price: {highest_price:.2f}")
    report.append(f"Lowest Closing Price: {lowest_price:.2f}")
    report.append(f"Overall Price Change: {price_change:.2f}%")

    report.append("\n" + "-" * 55)
    report.append("TECHNICAL INDICATORS")
    report.append("-" * 55)

    for column in ["SMA_20", "SMA_50", "RSI", "MACD"]:
        if column in df.columns:
            value = latest[column]

            if pd.notna(value):
                report.append(f"{column}: {value:.2f}")
            else:
                report.append(f"{column}: Not available")

    report.append("\n" + "-" * 55)
    report.append("LATEST STOCK ALERTS")
    report.append("-" * 55)

    if os.path.exists(ALERT_FILE):
        alerts_df = pd.read_csv(ALERT_FILE)

        if not alerts_df.empty:
            for _, alert in alerts_df.iterrows():
                report.append(
                    f"{alert['Alert']}: {alert['Message']}"
                )
        else:
            report.append("No alerts available.")
    else:
        report.append("Alert file not found. Run jobs.alerts first.")

    report.append("\n" + "=" * 55)
    report.append("END OF REPORT")
    report.append("=" * 55)

    # Save report
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(report))

    print("\nStock market report generated successfully!")
    print("\n".join(report))
    print("\nReport saved at:")
    print(REPORT_FILE)


if __name__ == "__main__":
    generate_report()
