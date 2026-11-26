
import os
import pandas as pd


def analyze_portfolio(portfolio, output_file):
    """
    Analyze a portfolio containing multiple stocks.

    portfolio format:
    {
        "TCS.NS": {"shares": 10, "buy_price": 3500},
        "RELIANCE.NS": {"shares": 5, "buy_price": 2500}
    }
    """

    try:
        print("\n========== PORTFOLIO ANALYSIS ==========")

        results = []

        for ticker, details in portfolio.items():

            shares = details["shares"]
            buy_price = details["buy_price"]

            file_name = f"{ticker.replace('.', '_')}_cleaned.csv"
            file_path = os.path.join("data", "processed", file_name)

            if not os.path.exists(file_path):
                print(f"Data file not found for {ticker}: {file_path}")
                continue

            df = pd.read_csv(file_path)

            if df.empty or "Close" not in df.columns:
                print(f"No valid price data for {ticker}")
                continue

            current_price = float(
                pd.to_numeric(df["Close"], errors="coerce").dropna().iloc[-1]
            )

            investment = shares * buy_price
            current_value = shares * current_price

            profit_loss = current_value - investment

            return_percentage = (
                profit_loss / investment
            ) * 100 if investment else 0

            results.append({
                "Ticker": ticker,
                "Shares": shares,
                "Buy_Price": buy_price,
                "Current_Price": current_price,
                "Investment": investment,
                "Current_Value": current_value,
                "Profit_Loss": profit_loss,
                "Return_Percentage": return_percentage
            })

        if not results:
            print("No portfolio data could be calculated.")
            return None

        portfolio_df = pd.DataFrame(results)

        total_investment = portfolio_df["Investment"].sum()
        total_value = portfolio_df["Current_Value"].sum()
        total_profit_loss = total_value - total_investment

        total_return = (
            total_profit_loss / total_investment
        ) * 100 if total_investment else 0

        portfolio_df["Allocation_Percentage"] = (
            portfolio_df["Current_Value"] / total_value
        ) * 100 if total_value else 0

        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        portfolio_df.to_csv(output_file, index=False)

        print("\nIndividual Stock Performance:")
        print(portfolio_df.to_string(index=False))

        print("\n========== TOTAL PORTFOLIO ==========")
        print(f"Total Investment: {total_investment:.2f}")
        print(f"Current Portfolio Value: {total_value:.2f}")
        print(f"Total Profit/Loss: {total_profit_loss:.2f}")
        print(f"Portfolio Return: {total_return:.2f}%")

        print("\nPortfolio saved to:", output_file)

        return portfolio_df

    except Exception as error:
        print("Portfolio analysis error:", error)
        return None


if __name__ == "__main__":

    # Example educational portfolio
    my_portfolio = {
        "TCS.NS": {
            "shares": 10,
            "buy_price": 3500
        }
    }

    output_path = "data/processed/portfolio_analysis.csv"

    analyze_portfolio(my_portfolio, output_path)
