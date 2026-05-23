import pandas as pd
import matplotlib.pyplot as plt
import sqlite3

df = pd.read_csv("C:/Users/GUGULOTH\OneDrive/Desktop/bhanu/Task1_Data_Wrangling/amazon_sales_data 2025.csv")

print("Dataset Loaded Successfully!\n")

print(df.head())

df.columns = (
    df.columns
    .str.strip()
    .str.replace(" ", "_")
    .str.lower()
)

print("\nUpdated Column Names:\n")
print(df.columns)
print("\nDataset Information:\n")
print(df.info())
print("\nMissing Values:\n")
print(df.isnull().sum())

print("\nDuplicate Rows:\n")
print(df.duplicated().sum())

df = df.drop_duplicates()

df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)

print("\nDate Column Converted Successfully!")

text_columns = [
    "product",
    "category",
    "customer_name",
    "customer_location",
    "payment_method",
    "status"
]

for col in text_columns:
    df[col] = df[col].astype(str).str.title().str.strip()

print("\nText Formatting Standardized!")
df["month"] = df["date"].dt.month_name()
df["year"] = df["date"].dt.year

print("\nFeature Engineering Completed!")

print("\nSummary Statistics:\n")
print(df.describe())
product_sales = df.groupby("product")["total_sales"].sum()
plt.figure(figsize=(12, 6))
product_sales.plot(kind="bar")
plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("sales_by_product.png")
plt.show()
print("\n  Product Graph Saved Successfully!")

connection = sqlite3.connect("amazon_sales.db")

df.to_sql(
    "sales",
    connection,
    if_exists="replace",
    index=False
)

print("\nDatabase Created Successfully!")

query1 = """
SELECT product,
SUM(total_sales) AS revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC
LIMIT 5
"""

top_products = pd.read_sql_query(query1, connection)

print("\nTop 5 Products by Revenue:\n")
print(top_products)

query2 = """
SELECT payment_method,
COUNT(*) AS usage_count
FROM sales
GROUP BY payment_method
ORDER BY usage_count DESC
"""

payment_methods = pd.read_sql_query(query2, connection)

print("\nMost Used Payment Methods:\n")
print(payment_methods)

query3 = """
SELECT category,
SUM(total_sales) AS revenue
FROM sales
GROUP BY category
ORDER BY revenue DESC
"""

category_revenue = pd.read_sql_query(query3, connection)

print("\nRevenue by Category:\n")
print(category_revenue)

df.to_csv(
    "cleaned_amazon_sales_data.csv",
    index=False
)

print("\nCleaned Dataset Saved Successfully!")

connection.close()

print("\nTASK 1 COMPLETED SUCCESSFULLY!")
