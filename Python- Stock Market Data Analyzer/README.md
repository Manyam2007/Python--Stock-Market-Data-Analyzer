# Python Stock Market Data Analyzer

## 1. Project Overview

The Python Stock Market Data Analyzer is a data analysis application that collects, processes, analyzes, and visualizes historical stock market data.

The project uses Python libraries and financial indicators to study stock price movements, evaluate trading strategies, analyze portfolios, and generate automated reports.

**Example stock:** TCS.NS (Tata Consultancy Services)

## 2. Project Objectives

- Collect historical stock market data.
- Clean and preprocess financial datasets.
- Calculate technical indicators.
- Analyze stock price trends and returns.
- Backtest moving-average crossover strategies.
- Analyze portfolio performance.
- Store stock data using SQLite.
- Generate interactive visualizations and dashboards.
- Provide stock information through a REST API.
- Generate technical-indicator alerts and reports.

## 3. Technologies Used

- Python
- Pandas and NumPy
- yfinance
- Matplotlib and Plotly
- Streamlit
- FastAPI
- SQLite
- Scikit-learn

## 4. Project Features

### Data Collection
Downloads historical stock market data using Yahoo Finance.

### Data Cleaning
Handles missing values, duplicate records, and incorrect data types.

### Technical Indicators
Calculates:
- SMA 20 and SMA 50
- EMA 20 and EMA 50
- Relative Strength Index (RSI)
- Moving Average Convergence Divergence (MACD)
- Bollinger Bands

### Stock Analysis
Calculates daily returns, cumulative returns, volatility, and drawdown.

### Backtesting
Evaluates a moving-average crossover strategy using historical data.

### Portfolio Analysis
Calculates portfolio value and performance using sample investment data.

### Visualization
Generates stock price, indicator, and performance charts.

### Database
Stores stock prices and analysis information using SQLite.

### Interactive Dashboard
Provides an interactive Streamlit dashboard.

### REST API
Provides stock data and analysis through FastAPI endpoints.

### Automated Alerts
Generates alerts based on moving averages and RSI.

### Automated Reports
Creates a text report containing price summaries, technical indicators, and alerts.

## 5. Project Structure

```text
Python-Stock-Market-Data-Analyzer/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│
├── src/
│   ├── ingest.py
│   ├── data_cleaning.py
│   ├── indicators.py
│   ├── analysis.py
│   ├── backtest.py
│   ├── portfolio.py
│   ├── visualization.py
│   └── reporting.py
│
├── db/
│   ├── schema.sql
│   ├── database.py
│   └── stock_market.db
│
├── api/
│   └── app.py
│
├── dashboard/
│   └── app.py
│
├── jobs/
│   └── alerts.py
│
├── outputs/
│   ├── charts/
│   └── reports/
│
├── main.py
├── requirements.txt
└── README.md
```

## 6. Installation

Clone or download the project.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## 7. Running the Project

Run the modules from the project root directory.

Download stock data:

```bash
python -m src.ingest
```

Clean stock data:

```bash
python -m src.data_cleaning
```

Calculate technical indicators:

```bash
python -m src.indicators
```

Perform stock analysis:

```bash
python -m src.analysis
```

Generate charts:

```bash
python -m src.visualization
```

Run backtesting:

```bash
python -m src.backtest
```

Analyze portfolio:

```bash
python -m src.portfolio
```

Initialize the database:

```bash
python -m db.database
```

Generate stock alerts:

```bash
python -m jobs.alerts
```

Generate market report:

```bash
python -m src.reporting
```

Start the Streamlit dashboard:

```bash
python -m streamlit run dashboard/app.py
```

Start the FastAPI backend in a separate terminal:

```bash
python -m uvicorn api.app:app --reload
```

Open the API documentation:

http://127.0.0.1:8000/docs

## 8. Sample Report

The report includes:

- Latest closing price
- Highest and lowest closing prices
- Overall price change
- SMA 20 and SMA 50
- RSI and MACD
- Latest stock alerts

Generated reports are stored in `outputs/reports/`.

## 9. Disclaimer

This project is developed for educational and research purposes only. Technical indicators and backtesting results do not guarantee future stock market performance. This application does not provide financial or investment advice.