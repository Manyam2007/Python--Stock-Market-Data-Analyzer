
import os
import pandas as pd
from ta.momentum import RSIIndicator
from ta.trend import MACD
from ta.volatility import BollingerBands


def calculate_indicators(input_file, output_file):
    """
    Calculate technical indicators for stock market data.
    """

    try:
        print("\nLoading cleaned stock data...")

        df = pd.read_csv(input_file)

        if df.empty:
            print("Error: The input file contains no data.")
            return None

        # Ensure Close column is numeric
        df["Close"] = pd.to_numeric(df["Close"], errors="coerce")
        df.dropna(subset=["Close"], inplace=True)

        if len(df) < 20:
            print("Error: At least 20 records are required.")
            return None

        # Simple Moving Averages
        df["SMA_20"] = df["Close"].rolling(window=20).mean()
        df["SMA_50"] = df["Close"].rolling(window=50).mean()

        # Exponential Moving Averages
        df["EMA_20"] = df["Close"].ewm(
            span=20, adjust=False
        ).mean()

        df["EMA_50"] = df["Close"].ewm(
            span=50, adjust=False
        ).mean()

        # Relative Strength Index
        df["RSI"] = RSIIndicator(
            close=df["Close"], window=14
        ).rsi()

        # MACD
        macd = MACD(close=df["Close"])

        df["MACD"] = macd.macd()
        df["MACD_Signal"] = macd.macd_signal()
        df["MACD_Diff"] = macd.macd_diff()

        # Bollinger Bands
        bollinger = BollingerBands(
            close=df["Close"], window=20, window_dev=2
        )

        df["BB_Upper"] = bollinger.bollinger_hband()
        df["BB_Lower"] = bollinger.bollinger_lband()
        df["BB_Middle"] = bollinger.bollinger_mavg()

        # Save processed data
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        df.to_csv(output_file, index=False)

        print("\nTechnical indicators calculated successfully!")
        print("\nLatest indicator values:")

        indicator_columns = [
            "Close", "SMA_20", "SMA_50",
            "EMA_20", "EMA_50", "RSI",
            "MACD", "MACD_Signal",
            "BB_Upper", "BB_Lower"
        ]

        print(df[indicator_columns].tail())

        print("\nSaved file:", output_file)

        return df

    except Exception as error:
        print("Error calculating indicators:", error)
        return None


if __name__ == "__main__":

    input_path = "data/processed/TCS_NS_cleaned.csv"
    output_path = "data/processed/TCS_NS_indicators.csv"

    calculate_indicators(input_path, output_path)
