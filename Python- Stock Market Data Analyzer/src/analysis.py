
import os
import pandas as pd


def analyze_stock(input_file, output_file):
    """
    Analyze stock returns, volatility, and risk.
    """

    try:
        print("\nLoading stock indicator data...")

        df = pd.read_csv(input_file)

        if df.empty:
            print("Error: Input file is empty.")
            return None

        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
        df["Close"] = pd.to_numeric(df["Close"], errors="coerce")

        df.dropna(subset=["Date", "Close"], inplace=True)
        df.sort_values("Date", inplace=True)
        df.reset_index(drop=True, inplace=True)

        # Calculate daily percentage returns
        df["Daily_Return"] = df["Close"].pct_change()

        # Calculate cumulative returns
        df["Cumulative_Return"] = (
            (1 + df["Daily_Return"].fillna(0)).cumprod() - 1
        )

        # Calculate running maximum price
        df["Running_Max"] = df["Close"].cummax()

        # Calculate drawdown
        df["Drawdown"] = (
            df["Close"] / df["Running_Max"]
        ) - 1

        # Calculate summary statistics
        average_return = df["Daily_Return"].mean()
        daily_volatility = df["Daily_Return"].std()

        annualized_return = (
            (1 + average_return) ** 252 - 1
            if pd.notna(average_return) else None
        )

        annualized_volatility = (
            daily_volatility * (252 ** 0.5)
            if pd.notna(daily_volatility) else None
        )

        maximum_drawdown = df["Drawdown"].min()

        total_return = df["Cumulative_Return"].iloc[-1]

        # Save analyzed data
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        df.to_csv(output_file, index=False)

        # Display results
        print("\n========== STOCK ANALYSIS ==========")

        print(f"Total Return: {total_return:.2%}")
        print(f"Average Daily Return: {average_return:.4%}")
        print(f"Annualized Return (approx.): {annualized_return:.2%}")
        print(f"Daily Volatility: {daily_volatility:.4%}")
        print(f"Annualized Volatility: {annualized_volatility:.2%}")
        print(f"Maximum Drawdown: {maximum_drawdown:.2%}")

        print("\nAnalyzed data saved to:", output_file)

        return df

    except Exception as error:
        print("Analysis error:", error)
        return None


if __name__ == "__main__":

    input_path = "data/processed/TCS_NS_indicators.csv"
    output_path = "data/processed/TCS_NS_analysis.csv"

    analyze_stock(input_path, output_path)
