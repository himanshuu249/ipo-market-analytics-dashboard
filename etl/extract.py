import requests
import pandas as pd
from pathlib import Path


class IPODataExtractor:

    def __init__(self):
        self.output_path = Path("data/raw")

    def fetch_sample_data(self):
        url = "https://jsonplaceholder.typicode.com/users"

        response = requests.get(url, timeout=30)
        response.raise_for_status()

        return pd.json_normalize(response.json())

    def save_data(self, df):
        self.output_path.mkdir(parents=True, exist_ok=True)

        output_file = self.output_path / "ipo_raw_data.csv"

        df.to_csv(output_file, index=False)

        print(f"Data saved to: {output_file}")

    def run(self):
        print("Fetching data...")

        df = self.fetch_sample_data()

        print(f"Records Retrieved: {len(df)}")

        self.save_data(df)

        return df


if __name__ == "__main__":
    extractor = IPODataExtractor()
    extractor.run()