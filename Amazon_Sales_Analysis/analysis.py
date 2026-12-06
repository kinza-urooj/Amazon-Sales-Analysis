
from pathlib import Path

def generate_report(df):
    output_dir = Path(__file__).parent / "outputs"
    output_dir.mkdir(exist_ok=True)

    print("\n========== STATISTICAL ANALYSIS ==========")
    print("\nDataset shape:", df.shape)

    numeric_data = df.select_dtypes(include="number")

    print("\nDescriptive Statistics:")
    print(numeric_data.describe())

    if "rating" in df.columns:
        print("\nAverage Rating:", round(df["rating"].mean(), 2))
        print("Highest Rating:", df["rating"].max())
        print("Lowest Rating:", df["rating"].min())

    if "discount_percentage" in df.columns:
        print(
            "\nAverage Discount:",
            round(df["discount_percentage"].mean(), 2), "%"
        )

    if "discounted_price" in df.columns:
        print(
            "\nAverage Discounted Price:",
            round(df["discounted_price"].mean(), 2)
        )

    if "main_category" in df.columns:
        print("\nTop 10 Categories:")
        print(df["main_category"].value_counts().head(10))

        category_report = (
            df.groupby("main_category")
            .agg(
                product_count=("main_category", "size"),
                average_rating=("rating", "mean")
            )
            .sort_values("product_count", ascending=False)
        )

        category_report.to_csv(
            output_dir / "category_analysis.csv"
        )

    numeric_data.describe().to_csv(
        output_dir / "statistical_report.csv"
    )

    print("\nReports saved in outputs folder.")
