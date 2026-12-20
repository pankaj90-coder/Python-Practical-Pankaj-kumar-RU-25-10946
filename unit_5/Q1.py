
import pandas as pd
import numpy as np

data = {
    "Order_ID": range(1001, 1017),

    "Date": pd.date_range(
        start="2026-01-01",
        periods=16
    ),

    "Region": [
        "North", "South", "East", "West",
        "North", "South", "East", "West",
        "North", "South", "East", "West",
        "North", "South", "East", "West"
    ],

    "Category": [
        "Electronics", "Clothing", "Electronics", "Food",
        "Clothing", "Food", "Electronics", "Clothing",
        "Food", "Electronics", "Food", "Electronics",
        "Clothing", "Food", "Clothing", "Food"
    ],

    "Product": [
        "Phone", "Shirt", "Laptop", "Rice",
        "Shoes", "Tea", "Tablet", "Jacket",
        "Oil", "Phone", "Wheat", "Monitor",
        "Shirt", "Rice", "Shoes", "Tea"
    ],

    "Units_Sold": [
        2, 5, np.nan, 10,
        2, 4, 3, 1,
        6, 1, 8, 2,
        3, 7, 2, 5
    ],

    "Unit_Price": [
        300, 25, 900, 12,
        60, 15, 150, np.nan,
        20, 300, 10, 180,
        25, 12, 60, 15
    ]
}

df = pd.DataFrame(data)

# Add duplicate rows
df = pd.concat([
    df,
    df.iloc[[0, 4]]
], ignore_index=True)

print("Original Data:")
print(df)

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Series arithmetic
units = df["Units_Sold"]
price = df["Unit_Price"]

df["Total_Sales"] = units * price

print("\nCleaned Data:")
print(df)

# loc
print("\nNorth Region:")
print(df.loc[df["Region"] == "North"])

# iloc
print("\nFirst Five Rows:")
print(df.iloc[:5])

# Group by Region
print("\nRegion Summary:")
print(
    df.groupby("Region")["Total_Sales"].agg(
        ["sum", "mean", "count"]
    )
)

# Group by Category
print("\nCategory Summary:")
print(
    df.groupby("Category")["Total_Sales"].agg(
        ["sum", "mean", "count"]
    )
)

# Describe
print("\nStatistical Description:")
print(df.describe())

# Save output
df.to_csv("cleaned_sales.csv", index=False)

print("\nCSV file saved successfully")