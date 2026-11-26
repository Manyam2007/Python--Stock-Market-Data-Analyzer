
import os
import sqlite3
import pandas as pd


# Project paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DB_PATH = os.path.join(BASE_DIR, "db", "stock_market.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "db", "schema.sql")


def get_connection():
    """Connect to the SQLite database."""
    return sqlite3.connect(DB_PATH)


def initialize_database():
    """Create database tables using schema.sql."""

    try:
        with get_connection() as connection:
            with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
                schema = file.read()

            connection.executescript(schema)

        print("Database initialized successfully!")
        print("Database location:", DB_PATH)

    except Exception as error:
        print("Database initialization error:", error)


def save_stock_data(ticker, csv_file):
    """Save historical stock prices from CSV into SQLite."""

    try:
        df = pd.read_csv(csv_file)

        required = ["Date", "Open", "High", "Low", "Close", "Volume"]

        for column in required:
            if column not in df.columns:
                raise ValueError(f"Missing required column: {column}")

        records = []

        for _, row in df.iterrows():
            records.append((
                ticker,
                str(row["Date"]),
                *[
                    None if pd.isna(row[column])
                    else float(row[column])
                    for column in ["Open", "High", "Low", "Close"]
                ],
                None if pd.isna(row["Volume"])
                else int(row["Volume"])
            ))

        with get_connection() as connection:
            connection.executemany(
                """
                INSERT OR REPLACE INTO stock_prices
                (ticker, date, open, high, low, close, volume)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                records
            )

        print(f"Saved {len(records)} stock price records for {ticker}.")

    except Exception as error:
        print("Stock data saving error:", error)


def save_analysis_data(ticker, csv_file):
    """Save technical indicators and returns into SQLite."""

    try:
        df = pd.read_csv(csv_file)

        columns = [
            "Date", "SMA_20", "SMA_50", "EMA_20",
            "EMA_50", "RSI", "MACD", "MACD_Signal",
            "Daily_Return"
        ]

        for column in columns:
            if column not in df.columns:
                df[column] = None

        records = []

        for _, row in df.iterrows():
            values = [row[column] for column in columns[1:]]

            records.append((
                ticker,
                str(row["Date"]),
                *[
                    None if pd.isna(value) else float(value)
                    for value in values
                ]
            ))

        with get_connection() as connection:
            connection.executemany(
                """
                INSERT OR REPLACE INTO stock_analysis
                (
                    ticker, date, sma_20, sma_50, ema_20,
                    ema_50, rsi, macd, macd_signal, daily_return
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                records
            )

        print(f"Saved {len(records)} analysis records for {ticker}.")

    except Exception as error:
        print("Analysis saving error:", error)


def save_portfolio(csv_file):
    """Save portfolio holdings from a CSV file."""

    try:
        df = pd.read_csv(csv_file)

        with get_connection() as connection:
            connection.execute("DELETE FROM portfolio")

            for _, row in df.iterrows():
                connection.execute(
                    """
                    INSERT INTO portfolio
                    (ticker, shares, buy_price)
                    VALUES (?, ?, ?)
                    """,
                    (
                        str(row["Ticker"]),
                        float(row["Shares"]),
                        float(row["Buy_Price"])
                    )
                )

        print("Portfolio saved successfully!")

    except Exception as error:
        print("Portfolio saving error:", error)


def show_database_records():
    """Display the number of saved records."""

    try:
        with get_connection() as connection:

            for table in [
                "stock_prices",
                "stock_analysis",
                "portfolio"
            ]:
                result = connection.execute(
                    f"SELECT COUNT(*) FROM {table}"
                ).fetchone()

                print(f"{table}: {result[0]} records")

    except Exception as error:
        print("Database reading error:", error)


if __name__ == "__main__":

    initialize_database()

    save_stock_data(
        "TCS.NS",
        os.path.join(BASE_DIR, "data", "processed",
                     "TCS_NS_cleaned.csv")
    )

    save_analysis_data(
        "TCS.NS",
        os.path.join(BASE_DIR, "data", "processed",
                     "TCS_NS_analysis.csv")
    )

    save_portfolio(
        os.path.join(BASE_DIR, "data", "processed",
                     "portfolio_analysis.csv")
    )

    print("\n========== DATABASE SUMMARY ==========")
    show_database_records()
