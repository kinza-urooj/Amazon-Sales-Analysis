
import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).parent
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

def convert_to_number(series):
    """Convert prices, percentages and numeric text into numbers."""
    cleaned = (
        series.astype(str)
        .str.replace(",", "", regex=False)
        .str.replace("₹", "", regex=False)
        .str.replace("$", "", regex=False)
        .str.replace("%", "", regex=False)
        .str.strip()
        .str.extract(r"(-?\d+\.?\d*)")[0]
    )
    return pd.to_numeric(cleaned, errors="coerce")


def clean_data():
    file_path = BASE_DIR / "amazon.csv"

    if not file_path.exists():
        raise FileNotFoundError(
            "amazon.csv not found. Put it inside Amazon_Sales_Analysis folder."
        )

    df = pd.read_csv(file_path)

    print("\n========== ORIGINAL DATA ==========")
    print("Shape:", df.shape)
    print(df.head())
    print("\nMissing values:\n", df.isnull().sum())
    print("\nDuplicate rows:", df.duplicated().sum())

    # Standardize column names
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace(r"[^a-z0-9_]", "", regex=True)
    )

    # Remove duplicate rows
    df = df.drop_duplicates().copy()

    # Convert numeric columns
    numeric_columns = [
        "discounted_price",
        "actual_price",
        "discount_percentage",
        "rating",
        "rating_count"
    ]

    for column in numeric_columns:
        if column in df.columns:
            df[column] = convert_to_number(df[column])

    # Remove invalid values
    if "rating" in df.columns:
        df.loc[~df["rating"].between(0, 5), "rating"] = np.nan

    for column in ["discounted_price", "actual_price", "rating_count"]:
        if column in df.columns:
            df.loc[df[column] < 0, column] = np.nan

    if "discount_percentage" in df.columns:
        df.loc[
            ~df["discount_percentage"].between(0, 100),
            "discount_percentage"
        ] = np.nan

    # Fill missing text values
    for column in df.select_dtypes(include="object").columns:
        df[column] = df[column].fillna("Unknown").str.strip()

    print("\n========== CLEANED DATA ==========")
    print("New shape:", df.shape)
    print("\nMissing values:\n", df.isnull().sum())
    print("\nData types:\n", df.dtypes)

    df.to_csv(OUTPUT_DIR / "amazon_cleaned.csv", index=False)
    df.to_excel(OUTPUT_DIR / "amazon_cleaned.xlsx", index=False)

    print("\nCleaned CSV and Excel files saved in outputs folder.")

    return df
