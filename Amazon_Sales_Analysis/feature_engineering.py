import pandas as pd
import numpy as np


def create_features(df):
    df = df.copy()

    # Calculate money saved
    if {"actual_price", "discounted_price"}.issubset(df.columns):
        df["price_savings"] = (
            df["actual_price"] - df["discounted_price"]
        ).clip(lower=0)

    # Extract main product category
    if "category" in df.columns:
        df["main_category"] = (
            df["category"]
            .astype(str)
            .str.split("|")
            .str[0]
            .str.strip()
        )

    # Group products by rating
    if "rating" in df.columns:
        df["rating_group"] = np.select(
            [
                df["rating"] >= 4,
                df["rating"] >= 3,
                df["rating"] < 3
            ],
            [
                "High Rating",
                "Average Rating",
                "Low Rating"
            ],
            default="Not Rated"
        )

    # Group products by discount
    if "discount_percentage" in df.columns:
        df["discount_group"] = pd.cut(
            df["discount_percentage"],
            bins=[-1, 20, 40, 60, 80, 100],
            labels=["0-20%", "21-40%", "41-60%", "61-80%", "81-100%"]
        )

    return df
