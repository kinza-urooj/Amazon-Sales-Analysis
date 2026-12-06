# Amazon Product Data Analysis

## Project Overview

This project focuses on cleaning, analyzing, and visualizing Amazon product data using Python.

The goal is to explore product prices, discounts, ratings, and categories to discover useful insights through data analysis and visualization.

## Objectives

- Understand and explore the dataset.
- Handle missing values and duplicate records.
- Clean and convert numerical columns.
- Identify invalid data values.
- Create new features using feature engineering.
- Perform exploratory data analysis (EDA).
- Generate charts and statistical reports.
- Export cleaned data into CSV and Excel formats.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- OpenPyXL

## Project Structure

```text
Amazon_Sales_Analysis/
│
├── amazon.csv
├── cleaning.py
├── feature_engineering.py
├── eda.py
├── analysis.py
├── main.py
├── README.md
│
└── outputs/
    ├── amazon_cleaned.csv
    ├── amazon_cleaned.xlsx
    ├── statistical_report.csv
    ├── category_analysis.csv
    │
    └── charts/
```

## Data Cleaning

The cleaning process includes:

- Removing duplicate records.
- Handling missing text values.
- Converting price and rating columns into numerical values.
- Handling invalid ratings and prices.
- Standardizing column names.

## Feature Engineering

New features are created, including:

- Price Savings
- Main Category
- Rating Group
- Discount Group

## Exploratory Data Analysis

The project generates visualizations such as:

- Top 10 Product Categories
- Product Rating Distribution
- Discount Percentage Distribution
- Discounted Price Distribution
- Price vs Rating
- Correlation Heatmap
- Average Rating by Category

## Statistical Analysis

The project calculates:

- Average product rating
- Highest and lowest ratings
- Average discount percentage
- Average discounted price
- Category-wise product statistics

## Installation

Install the required libraries:

```bash
python -m pip install pandas numpy matplotlib seaborn openpyxl
```

## How to Run

1. Download or clone this repository.
2. Place `amazon.csv` inside the project folder.
3. Open the folder in VS Code.
4. Install the required libraries.
5. Run the following command:

```bash
python main.py
```

## Output

After successful execution, the `outputs` folder contains:

- Cleaned CSV dataset
- Cleaned Excel dataset
- Statistical report
- Category analysis
- Data visualization charts

## Note

This project analyzes product-level information such as prices, ratings, discounts, and categories. It does not necessarily represent actual Amazon transaction or revenue data.

## Author

Python Data Analysis Project
