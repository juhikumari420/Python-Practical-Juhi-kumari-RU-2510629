# Name: Juhi Kumari
# Roll No: RU-25-10629
# Unit: 5
# Question: 5.1

import pandas as pd


df = pd.DataFrame({
    "Order_ID": range(1, 16),
    "Date": pd.date_range("2026-12-01", periods=15),
    "Region": ["North", "South", "East"] * 5,
    "Category": ["Electronics", "Clothing", "Food", "Food", "Clothing"] * 3,
    "Product": ["Phone", "Shirt", "Rice", "Oil", "Jeans"] * 3,
    "Units_Sold": [5, 3, None, 8, 6] * 3,
    "Unit_Price": [500, 300, 100, None, 700] * 3
})

df = pd.concat([df, df.head(2)], ignore_index=True)
print("Rows with duplicates:", len(df))
df = df.drop_duplicates()
print("Rows after removing:", len(df))


df = df.fillna({"Units_Sold": df["Units_Sold"].median(),
                "Unit_Price": df["Unit_Price"].median()})

df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
print(df)


print(df.loc[df["Region"] == "North"])
print(df.iloc[:5])


print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))


print(df.describe())