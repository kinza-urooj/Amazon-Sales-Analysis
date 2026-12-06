import pandas as pd
import numpy as np
from cleaning import clean_data
from feature_engineering import create_features
from eda import create_charts
from analysis import generate_report
from pathlib import Path

def main():
    print("\n================================")
    print("   AMAZON DATA ANALYSIS PROJECT")
    print("================================")

    # Step 1: Clean dataset
    df = clean_data()

    # Step 2: Create new features
    df = create_features(df)

    # Save final dataset with new features
    output_dir = Path(__file__).parent / "outputs"
    df.to_csv(output_dir / "amazon_cleaned.csv", index=False)
    df.to_excel(output_dir / "amazon_cleaned.xlsx", index=False)

    # Step 3: Generate charts
    create_charts(df)

    # Step 4: Statistical analysis
    generate_report(df)

    print("\n================================")
    print("PROJECT COMPLETED SUCCESSFULLY!")
    print("Check your outputs folder.")
    print("================================")

if __name__ == "__main__":
    main()
