
import numpy as np
import pandas as pd

pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 20)

data = {
    "Order_ID":   [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015, 1003, 1010],
    "Date":       pd.date_range("2026-11-01", periods=15, freq="2D").tolist() + [pd.Timestamp("2026-11-05"), pd.Timestamp("2026-11-19")],
    "Region":     ["North", "South", "East", "West", "North", np.nan, "East", "West", "South", "North", "East", "West", "South", "North", "East", "East", "North"],
    "Category":   ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery", np.nan, "Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery", np.nan],
    "Product":    ["Laptop", "Jeans", "Rice", "Phone", "Shirt", "Oil", "Tablet", "Jacket", "Wheat", "Camera", "Laptop", "Shoes", "Sugar", "Phone", "Shirt", "Rice", "Camera"],
    "Units_Sold": [5, 12, 40, 8, 20, 30, np.nan, 7, 50, 3, 4, 15, 45, 6, 22, 40, 3],
    "Unit_Price": [55000, 1800, 60, 30000, 900, 150, 25000, 4500, np.nan, 40000, 55000, 2500, 45, 30000, 900, 60, 40000],
}
df = pd.DataFrame(data)
print("RAW DATA SHAPE:", df.shape)
print("Missing values:\n", df.isna().sum())

df = df.drop_duplicates().reset_index(drop=True)
print("\nAfter removing duplicates:", df.shape)


for col in ["Units_Sold", "Unit_Price"]:
    df[col] = df[col].fillna(df[col].median())
for col in ["Region", "Category"]:
    df[col] = df[col].fillna(df[col].mode()[0])
print("Missing after imputation:", int(df.isna().sum().sum()))


df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nCLEAN DATA\n", df.head(10))
print("\nloc  - North region orders with sales > 100000:\n",
      df.loc[(df["Region"] == "North") & (df["Total_Sales"] > 100000), ["Order_ID", "Product", "Total_Sales"]])
print("\niloc - first 3 rows, columns 0-3:\n", df.iloc[:3, :4])

print("\nSummary by Region:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nSummary by Category:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nRegion x Category (multi-agg):\n",
      df.groupby(["Region", "Category"]).agg(total=("Total_Sales", "sum"), avg_units=("Units_Sold", "mean"), orders=("Order_ID", "count")))
print("\ndescribe():\n", df.describe())
df.to_csv("clean_sales.csv", index=False)
