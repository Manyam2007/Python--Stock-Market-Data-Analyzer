
import os
import pandas as pd

# Project paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_FILE = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "TCS_NS_indicators.csv"
)

OUTPUT_DIR = os.path.join(BASE_DIR, "outputs", "reports")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "stock_alerts.csv")


def generate_alerts():

    if not os.path.exists(DATA_FILE):
        print("Indicator data file not found:", DATA_FILE)
        return

    df = pd.read_csv(DATA_FILE)

    if df.empty:
        print("No stock data available.")
        return

    # Check required columns
    required_columns = ["Date", "Close", "SMA_20", "SMA_50", "RSI"]

    missing_columns = [
        col for col in required_columns if col not in df.columns
    ]

    if missing_columns:
        print("Missing columns:", missing_columns)
        print("Available columns:", df.columns.tolist())
        return

    # Get latest stock record
    latest = df.iloc[-1]

    close_price = latest["Close"]
    sma20 = latest["SMA_20"]
    sma50 = latest["SMA_50"]
    rsi = latest["RSI"]

    alerts = []

    # Moving Average signals
    if pd.notna(sma20) and pd.notna(sma50):

        if sma20 > sma50:
            alerts.append({
                "Date": latest["Date"],
                "Ticker": "TCS.NS",
                "Alert": "BUY SIGNAL",
                "Message": "SMA 20 is above SMA 50"
            })

        elif sma20 < sma50:
            alerts.append({
                "Date": latest["Date"],
                "Ticker": "TCS.NS",
                "Alert": "SELL SIGNAL",
                "Message": "SMA 20 is below SMA 50"
            })

    # RSI alerts
    if pd.notna(rsi):

        if rsi < 30:
            alerts.append({
                "Date": latest["Date"],
                "Ticker": "TCS.NS",
                "Alert": "OVERSOLD",
                "Message": "RSI is below 30"
            })

        elif rsi > 70:
            alerts.append({
                "Date": latest["Date"],
                "Ticker": "TCS.NS",
                "Alert": "OVERBOUGHT",
                "Message": "RSI is above 70"
            })

    # Latest price information
    alerts.append({
        "Date": latest["Date"],
        "Ticker": "TCS.NS",
        "Alert": "LATEST PRICE",
        "Message": f"Latest closing price: {close_price}"
    })

    # Save alerts
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    alerts_df = pd.DataFrame(alerts)
    alerts_df.to_csv(OUTPUT_FILE, index=False)

    print("\nStock alerts generated successfully!")
    print("\nGenerated Alerts:")
    print(alerts_df.to_string(index=False))

    print("\nFile saved at:")
    print(OUTPUT_FILE)


if __name__ == "__main__":
    generate_alerts()
