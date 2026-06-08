import pandas as pd
from pathlib import Path


class IPODataLoader:

    def __init__(self):
        self.input_file = Path(
            "data/processed/ipo_clean_data.csv"
        )

    def load_data(self):
        df = pd.read_csv(self.input_file)

        print("\nData Preview:")
        print(df.head())

        print("\nRecords Loaded:")
        print(len(df))

        return df


if __name__ == "__main__":
    loader = IPODataLoader()
    loader.load_data()