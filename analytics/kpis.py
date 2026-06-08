import pandas as pd


class KPIEngine:

    def __init__(self, file_path):
        self.df = pd.read_csv(file_path)

    def generate_kpis(self):

        kpis = {
            "Total Records": len(self.df),
            "Total Columns": len(self.df.columns),
            "Missing Values": self.df.isnull().sum().sum(),
            "Duplicate Records": self.df.duplicated().sum()
        }

        return kpis


if __name__ == "__main__":

    engine = KPIEngine(
        "data/processed/ipo_clean_data.csv"
    )

    kpis = engine.generate_kpis()

    print("\nIPO KPI Dashboard\n")

    for key, value in kpis.items():
        print(f"{key}: {value}")