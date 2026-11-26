
import os
import pandas as pd


def clean_stock_data(input_file, output_file):
    """
    Clean historical stock market data.
    """

    try:
        print("\nLoading stock data...")

        df = pd.read_csv(input_file)

        print("Original records:", len(df))

        # Convert Date column
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

        # Remove rows with invalid dates
        df.dropna(subset=["Date"], inplace=True)

        # Remove duplicate records
        df.drop_duplicates(inplace=True)

        # Convert numerical columns
        numeric_columns = [
            "Open", "High", "Low", "Close", "Volume"
        ]

        for column in numeric_columns:
            if column in df.columns:
                df[column] = pd.to_numeric(
                    df[column], errors="coerce"
                )

        # Remove rows with missing essential values
        required_columns = [
            column for column in ["Open", "High", "Low", "Close"]
            if column in df.columns
        ]

        df.dropna(subset=required_columns, inplace=True)

        # Fill missing volume with zero
        if "Volume" in df.columns:
            df["Volume"] = df["Volume"].fillna(0)

        # Sort by date
        df.sort_values(by="Date", inplace=True)

        # Reset index
        df.reset_index(drop=True, inplace=True)

        # Create output folder
        os.makedirs(os.path.dirname(output_file), exist_ok=True)

        # Save cleaned data
        df.to_csv(output_file, index=False)

        print("\nData cleaning completed!")
        print("Cleaned records:", len(df))
        print("Saved cleaned file:", output_file)

        print("\nCleaned data preview:")
        print(df.head())

        return df

    except Exception as error:
        print("Error cleaning data:", error)
        return None


if __name__ == "__main__":

    input_path = "data/raw/TCS_NS_historical.csv"
    output_path = "data/processed/TCS_NS_cleaned.csv"

    clean_stock_data(input_path, output_path)
