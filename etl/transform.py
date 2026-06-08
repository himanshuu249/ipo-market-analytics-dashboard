import pandas as pd
from pathlib import Path


class IPODataTransformer:

    def __init__(self):
        self.input_file = Path("data/raw/ipo_raw_data.csv")
        self.output_file = Path("data/processed/ipo_clean_data.csv")

    def load_data(self):
        return pd.read_csv(self.input_file)

    def clean_data(self, df):
        # Remove duplicates
        df = df.drop_duplicates()

        # Handle missing values
        df = df.fillna("Unknown")

        # Standardize column names
        df.columns = [
            col.lower().replace(".", "_")
            for col in df.columns
        ]

        return df

    def save_data(self, df):
        self.output_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        df.to_csv(
            self.output_file,
            index=False
        )

        print(
            f"Clean data saved to: {self.output_file}"
        )

    def run(self):
        print("Loading raw data...")

        df = self.load_data()

        print(f"Records Before Cleaning: {len(df)}")

        df = self.clean_data(df)

        print(f"Records After Cleaning: {len(df)}")

        self.save_data(df)

        return df


if __name__ == "__main__":
    transformer = IPODataTransformer()
    transformer.run()