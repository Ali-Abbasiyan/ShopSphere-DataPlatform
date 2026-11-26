
from pathlib import Path
import shutil
import kagglehub

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent
RAW_DIR = PROJECT_ROOT / "data" / "raw" / "brazilian_ecommerce"

DATASET_ID = "olistbr/brazilian-ecommerce"

EXPECTED_FILES = [
    "olist_orders_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_customers_dataset.csv",
    "olist_products_dataset.csv",
    "olist_sellers_dataset.csv",
    "olist_order_payments_dataset.csv",
    "olist_order_reviews_dataset.csv",
]


def download_dataset():
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    print("Downloading Olist dataset...")

    dataset_path = Path(
        kagglehub.dataset_download(DATASET_ID)
    )

    print(f"Downloaded to: {dataset_path}")

    print("Copying CSV files to Raw layer...")

    for filename in EXPECTED_FILES:
        source = dataset_path / filename
        destination = RAW_DIR / filename

        if not source.exists():
            raise FileNotFoundError(
                f"Dataset file not found: {filename}"
            )

        shutil.copy2(source, destination)

        print(f"Copied: {filename}")

    print("\nDataset download completed successfully!")
    print(f"Raw data location: {RAW_DIR}")


if __name__ == "__main__":
    download_dataset()
