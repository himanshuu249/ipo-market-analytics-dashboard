from extract import IPODataExtractor
from transform import IPODataTransformer
from load import IPODataLoader


def run_pipeline():

    print("=" * 50)
    print("IPO ETL PIPELINE STARTED")
    print("=" * 50)

    extractor = IPODataExtractor()
    extractor.run()

    transformer = IPODataTransformer()
    transformer.run()

    loader = IPODataLoader()
    loader.load_data()

    print("=" * 50)
    print("PIPELINE COMPLETED")
    print("=" * 50)


if __name__ == "__main__":
    run_pipeline()