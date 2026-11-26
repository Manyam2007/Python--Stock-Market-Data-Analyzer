import os
import yfinance as yf
import pandas as pd


def fetch_stock_data(ticker, start_date, end_date):
    """
    Download historical stock data from Yahoo Finance.
    """

    print(f"\nDownloading data for {ticker}...")

    try:
        stock = yf.download(
            ticker,
            start=start_date,
            end=end_date,
            auto_adjust=True,
            progress=False
        )

        if stock.empty:
            print("No stock data found. Check the ticker and dates.")
            return None

        # Handle multi-level column names returned by yfinance
        if isinstance(stock.columns, pd.MultiIndex):
            stock.columns = stock.columns.get_level_values(0)

        stock.reset_index(inplace=True)

        # Create output directory
        output_folder = os.path.join("data", "raw")
        os.makedirs(output_folder, exist_ok=True)

        # Save CSV file
        file_path = os.path.join(
            output_folder,
            f"{ticker.replace('.', '_')}_historical.csv"
        )

        stock.to_csv(file_path, index=False)

        print("\nData downloaded successfully!")
        print(f"Total records: {len(stock)}")
        print(f"Saved file: {file_path}")

        print("\nFirst five records:")
        print(stock.head())

        return stock

    except Exception as error:
        print(f"Error downloading stock data: {error}")
        return None


if __name__ == "__main__":
    fetch_stock_data(
        ticker="TCS.NS",
        start_date="2024-01-01",
        end_date="2025-01-01"
    )
