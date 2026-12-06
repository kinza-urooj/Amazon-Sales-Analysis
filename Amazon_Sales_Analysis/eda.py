
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

def create_charts(df):
    chart_dir = Path(__file__).parent / "outputs" / "charts"
    chart_dir.mkdir(parents=True, exist_ok=True)

    sns.set_theme(style="whitegrid")

    # 1. Top product categories
    if "main_category" in df.columns:
        top_categories = df["main_category"].value_counts().head(10)

        plt.figure(figsize=(11, 6))
        sns.barplot(x=top_categories.values, y=top_categories.index)
        plt.title("Top 10 Product Categories")
        plt.xlabel("Number of Products")
        plt.ylabel("Category")
        plt.tight_layout()
        plt.savefig(chart_dir / "category_chart.png")
        plt.close()

    # 2. Product rating distribution
    if "rating" in df.columns and df["rating"].notna().any():
        plt.figure(figsize=(9, 5))
        sns.histplot(df["rating"].dropna(), bins=10, kde=True)
        plt.title("Product Rating Distribution")
        plt.xlabel("Rating")
        plt.ylabel("Number of Products")
        plt.tight_layout()
        plt.savefig(chart_dir / "rating_distribution.png")
        plt.close()

    # 3. Discount distribution
    if "discount_percentage" in df.columns:
        values = df["discount_percentage"].dropna()
        if not values.empty:
            plt.figure(figsize=(9, 5))
            sns.histplot(values, bins=15, kde=True)
            plt.title("Discount Percentage Distribution")
            plt.xlabel("Discount Percentage")
            plt.tight_layout()
            plt.savefig(chart_dir / "discount_distribution.png")
            plt.close()

    # 4. Discounted price distribution
    if "discounted_price" in df.columns:
        values = df["discounted_price"].dropna()
        if not values.empty:
            plt.figure(figsize=(9, 5))
            sns.histplot(values, bins=20, kde=True)
            plt.title("Discounted Price Distribution")
            plt.xlabel("Discounted Price")
            plt.tight_layout()
            plt.savefig(chart_dir / "price_distribution.png")
            plt.close()

    # 5. Price vs rating
    if {"discounted_price", "rating"}.issubset(df.columns):
        plot_data = df[["discounted_price", "rating"]].dropna()
        if not plot_data.empty:
            plt.figure(figsize=(9, 5))
            sns.scatterplot(
                data=plot_data,
                x="discounted_price",
                y="rating",
                alpha=0.6
            )
            plt.title("Discounted Price vs Rating")
            plt.tight_layout()
            plt.savefig(chart_dir / "price_vs_rating.png")
            plt.close()

    # 6. Correlation heatmap
    numeric_df = df.select_dtypes(include="number")
    if numeric_df.shape[1] >= 2:
        plt.figure(figsize=(10, 7))
        sns.heatmap(
            numeric_df.corr(),
            annot=True,
            cmap="coolwarm",
            fmt=".2f"
        )
        plt.title("Correlation Heatmap")
        plt.tight_layout()
        plt.savefig(chart_dir / "correlation_heatmap.png")
        plt.close()

    # 7. Average rating by category
    if {"main_category", "rating"}.issubset(df.columns):
        category_rating = (
            df.groupby("main_category")["rating"]
            .mean()
            .dropna()
            .sort_values(ascending=False)
            .head(10)
        )

        if not category_rating.empty:
            plt.figure(figsize=(11, 6))
            sns.barplot(
                x=category_rating.values,
                y=category_rating.index
            )
            plt.title("Top Categories by Average Rating")
            plt.xlabel("Average Rating")
            plt.tight_layout()
            plt.savefig(chart_dir / "average_rating_by_category.png")
            plt.close()

    print("All available charts saved in outputs/charts.")
