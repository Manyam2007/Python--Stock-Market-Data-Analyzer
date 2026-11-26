
import os
import pandas as pd
import matplotlib.pyplot as plt


def generate_charts(input_file, output_folder):
    """
    Generate stock market analysis charts.
    """

    try:
        print("\nLoading analyzed stock data...")

        df = pd.read_csv(input_file)

        if df.empty:
            print("Error: No data available.")
            return

        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
        df.dropna(subset=["Date"], inplace=True)

        os.makedirs(output_folder, exist_ok=True)

        # Chart 1: Closing Price
        plt.figure(figsize=(12, 6))
        plt.plot(df["Date"], df["Close"], label="Closing Price")
        plt.title("Stock Closing Price")
        plt.xlabel("Date")
        plt.ylabel("Price")
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.savefig(os.path.join(output_folder, "closing_price.png"))
        plt.close()

        # Chart 2: Moving Averages
        plt.figure(figsize=(12, 6))
        plt.plot(df["Date"], df["Close"], label="Close")
        if "SMA_20" in df.columns:
            plt.plot(df["Date"], df["SMA_20"], label="SMA 20")
        if "SMA_50" in df.columns:
            plt.plot(df["Date"], df["SMA_50"], label="SMA 50")
        if "EMA_20" in df.columns:
            plt.plot(df["Date"], df["EMA_20"], label="EMA 20")
        plt.title("Stock Price and Moving Averages")
        plt.xlabel("Date")
        plt.ylabel("Price")
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.savefig(os.path.join(output_folder, "moving_averages.png"))
        plt.close()

        # Chart 3: RSI
        if "RSI" in df.columns:
            plt.figure(figsize=(12, 5))
            plt.plot(df["Date"], df["RSI"], label="RSI")
            plt.axhline(70, linestyle="--", label="Overbought (70)")
            plt.axhline(30, linestyle="--", label="Oversold (30)")
            plt.title("Relative Strength Index (RSI)")
            plt.xlabel("Date")
            plt.ylabel("RSI")
            plt.legend()
            plt.grid(True)
            plt.tight_layout()
            plt.savefig(os.path.join(output_folder, "rsi.png"))
            plt.close()

        # Chart 4: MACD
        if "MACD" in df.columns:
            plt.figure(figsize=(12, 5))
            plt.plot(df["Date"], df["MACD"], label="MACD")
            if "MACD_Signal" in df.columns:
                plt.plot(
                    df["Date"],
                    df["MACD_Signal"],
                    label="Signal Line"
                )
            plt.title("MACD Indicator")
            plt.xlabel("Date")
            plt.ylabel("MACD")
            plt.legend()
            plt.grid(True)
            plt.tight_layout()
            plt.savefig(os.path.join(output_folder, "macd.png"))
            plt.close()

        # Chart 5: Bollinger Bands
        if "BB_Upper" in df.columns and "BB_Lower" in df.columns:
            plt.figure(figsize=(12, 6))
            plt.plot(df["Date"], df["Close"], label="Close")
            plt.plot(df["Date"], df["BB_Upper"], label="Upper Band")
            plt.plot(df["Date"], df["BB_Lower"], label="Lower Band")
            if "BB_Middle" in df.columns:
                plt.plot(df["Date"], df["BB_Middle"], label="Middle Band")
            plt.title("Bollinger Bands")
            plt.xlabel("Date")
            plt.ylabel("Price")
            plt.legend()
            plt.grid(True)
            plt.tight_layout()
            plt.savefig(os.path.join(output_folder, "bollinger_bands.png"))
            plt.close()

        # Chart 6: Daily Returns
        if "Daily_Return" in df.columns:
            plt.figure(figsize=(12, 5))
            plt.plot(df["Date"], df["Daily_Return"], label="Daily Return")
            plt.title("Daily Stock Returns")
            plt.xlabel("Date")
            plt.ylabel("Return")
            plt.legend()
            plt.grid(True)
            plt.tight_layout()
            plt.savefig(os.path.join(output_folder, "daily_returns.png"))
            plt.close()

        print("\nAll charts generated successfully!")
        print("Charts saved in:", output_folder)

    except Exception as error:
        print("Visualization error:", error)


if __name__ == "__main__":

    input_path = "data/processed/TCS_NS_analysis.csv"
    output_path = "outputs/charts"

    generate_charts(input_path, output_path)
