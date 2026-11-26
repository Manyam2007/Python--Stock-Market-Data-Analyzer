
import os
import pandas as pd
from fastapi import FastAPI, HTTPException

# Project directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data", "processed")

# Initialize FastAPI
app = FastAPI(
    title="Stock Market Data Analyzer API",
    description="API for historical stock data, technical indicators and portfolio analysis.",
    version="1.0.0"
)

# Supported stocks
AVAILABLE_STOCKS = {
    "TCS.NS": "TCS_NS_analysis.csv"
}


def load_csv(filename):
    """Load a CSV file from the processed data folder."""

    file_path = os.path.join(DATA_DIR, filename)

    if not os.path.exists(file_path):
        raise HTTPException(
            status_code=404,
            detail=f"Data file not found: {filename}"
        )

    try:
        df = pd.read_csv(file_path)
        df = df.astype(object).where(pd.notna(df), None)
        return df

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


@app.get("/")
def home():
    return {
        "message": "Welcome to Stock Market Data Analyzer API",
        "version": "1.0.0",
        "documentation": "/docs"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "API is running successfully"
    }


@app.get("/stocks")
def get_available_stocks():
    return {
        "available_stocks": list(AVAILABLE_STOCKS.keys())
    }


@app.get("/stocks/{ticker}")
def get_stock_data(ticker: str):
    ticker = ticker.upper()

    if ticker not in AVAILABLE_STOCKS:
        raise HTTPException(
            status_code=404,
            detail="Stock ticker not supported"
        )

    df = load_csv(AVAILABLE_STOCKS[ticker])

    return {
        "ticker": ticker,
        "total_records": len(df),
        "data": df.to_dict(orient="records")
    }


@app.get("/analysis/{ticker}")
def get_stock_analysis(ticker: str):
    ticker = ticker.upper()

    if ticker not in AVAILABLE_STOCKS:
        raise HTTPException(
            status_code=404,
            detail="Stock ticker not supported"
        )

    df = load_csv(AVAILABLE_STOCKS[ticker])

    required_columns = ["Close"]

    for column in required_columns:
        if column not in df.columns:
            raise HTTPException(
                status_code=500,
                detail=f"Missing column: {column}"
            )

    close_prices = pd.to_numeric(
        df["Close"], errors="coerce"
    ).dropna()

    if close_prices.empty:
        raise HTTPException(
            status_code=404,
            detail="No valid closing prices available"
        )

    first_price = float(close_prices.iloc[0])
    latest_price = float(close_prices.iloc[-1])

    total_return = (
        (latest_price / first_price) - 1
    ) * 100 if first_price else 0

    result = {
        "ticker": ticker,
        "latest_price": latest_price,
        "average_price": float(close_prices.mean()),
        "total_price_change_percent": float(total_return)
    }

    # Include latest technical indicators when available
    for column in [
        "SMA_20", "SMA_50", "EMA_20",
        "EMA_50", "RSI", "MACD", "MACD_Signal"
    ]:
        if column in df.columns:
            values = pd.to_numeric(
                df[column], errors="coerce"
            ).dropna()

            result[column] = (
                float(values.iloc[-1]) if not values.empty else None
            )

    return result


@app.get("/portfolio")
def get_portfolio():
    filename = "portfolio_analysis.csv"
    df = load_csv(filename)

    return {
        "total_stocks": len(df),
        "portfolio": df.to_dict(orient="records")
    }
