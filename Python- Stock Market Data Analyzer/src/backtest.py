
import os
import pandas as pd


def run_backtest(input_file, output_file):
    """
    Backtest a moving average crossover strategy.
    """

    try:
        print("\nLoading stock data for backtesting...")

        df = pd.read_csv(input_file)

        if df.empty:
            print("Error: No stock data available.")
            return None

        # Convert columns
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
        df["Close"] = pd.to_numeric(df["Close"], errors="coerce")
        df["SMA_20"] = pd.to_numeric(df["SMA_20"], errors="coerce")
        df["SMA_50"] = pd.to_numeric(df["SMA_50"], errors="coerce")

        df.dropna(
            subset=["Date", "Close", "SMA_20", "SMA_50"],
            inplace=True
        )

        df.sort_values("Date", inplace=True)
        df.reset_index(drop=True, inplace=True)

        if len(df) < 2:
            print("Not enough valid data for backtesting.")
            return None

        # Generate trading signals
        df["Signal"] = 0

        df.loc[df["SMA_20"] > df["SMA_50"], "Signal"] = 1

        # Use previous day's signal to avoid look-ahead bias
        df["Position"] = df["Signal"].shift(1).fillna(0)

        # Calculate daily returns
        df["Daily_Return"] = df["Close"].pct_change().fillna(0)

        # Strategy returns
        df["Strategy_Return"] = (
            df["Position"] * df["Daily_Return"]
        )

        # Buy and hold returns
        df["Buy_Hold_Return"] = df["Daily_Return"]

        # Cumulative returns
        df["Strategy_Cumulative"] = (
            (1 + df["Strategy_Return"]).cumprod() - 1
        )

        df["Buy_Hold_Cumulative"] = (
            (1 + df["Buy_Hold_Return"]).cumprod() - 1
        )

        # Calculate strategy performance
        total_return = df["Strategy_Cumulative"].iloc[-1]
        buy_hold_return = df["Buy_Hold_Cumulative"].iloc[-1]

        # Maximum drawdown
        strategy_equity = 1 + df["Strategy_Cumulative"]
        running_peak = strategy_equity.cummax()

        drawdown = (strategy_equity / running_peak) - 1
        maximum_drawdown = drawdown.min()

        # Calculate completed trade win rate
        position_change = df["Position"].diff().fillna(0)
        entry_indices = df.index[position_change == 1].tolist()
        exit_indices = df.index[position_change == -1].tolist()

        completed_trade_returns = []

        for entry in entry_indices:
            exits = [index for index in exit_indices if index > entry]

            if exits:
                exit_index = exits[0]

                entry_price = df.loc[entry, "Close"]
                exit_price = df.loc[exit_index, "Close"]

                trade_return = (
                    exit_price / entry_price
                ) - 1

                completed_trade_returns.append(trade_return)

        if completed_trade_returns:
            winning_trades = sum(
                result > 0 for result in completed_trade_returns
            )

            win_rate = (
                winning_trades / len(completed_trade_returns)
            ) * 100
        else:
            win_rate = 0

        # Save results
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        df.to_csv(output_file, index=False)

        print("\n========== BACKTEST RESULTS ==========")

        print(f"Strategy Total Return: {total_return:.2%}")
        print(f"Buy and Hold Return: {buy_hold_return:.2%}")
        print(f"Maximum Drawdown: {maximum_drawdown:.2%}")
        print(f"Completed Trades: {len(completed_trade_returns)}")
        print(f"Win Rate: {win_rate:.2f}%")

        print("\nBacktest saved to:", output_file)

        return df

    except Exception as error:
        print("Backtesting error:", error)
        return None


if __name__ == "__main__":

    input_path = "data/processed/TCS_NS_analysis.csv"
    output_path = "data/processed/TCS_NS_backtest.csv"

    run_backtest(input_path, output_path)
