"""
Project : Sales Data Analysis
Week 3 Internship Assignment

Developed By : Gidda Vaibhav

Concepts Used:
- Pandas
- CSV File Handling
- Data Exploration
- Data Cleaning
- Data Analysis
- GroupBy
- Statistical Functions
"""

import pandas as pd

# ==============================
# LOAD DATASET
# ==============================

df = pd.read_csv("sales_data.csv")

# ==============================
# DATA EXPLORATION
# ==============================

print("\n===== FIRST 5 ROWS =====")
print(df.head())

print("\n===== DATASET SHAPE =====")
print(df.shape)

print("\n===== COLUMN NAMES =====")
print(df.columns)

print("\n===== DATASET INFO =====")
df.info()

print("\n===== SUMMARY STATISTICS =====")
print(df.describe())

# ==============================
# DATA CLEANING
# ==============================

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

print("\n===== DUPLICATE RECORDS =====")
print(df.duplicated().sum())

# Remove duplicate rows if any exist
df = df.drop_duplicates()

print("\nDataset cleaned successfully!")

# ==============================
# SALES DATA ANALYSIS
# ==============================

# Total Revenue
total_revenue = df["Total_Sales"].sum()

# Average Sales
average_sales = df["Total_Sales"].mean()

# Highest Sale
highest_sale = df["Total_Sales"].max()

# Lowest Sale
lowest_sale = df["Total_Sales"].min()

# Total Quantity Sold
total_quantity = df["Quantity"].sum()

# Number of Unique Products
unique_products = df["Product"].nunique()

# Best Selling Product
best_product = df.groupby("Product")["Quantity"].sum().idxmax()

# Sales by Region
sales_by_region = df.groupby("Region")["Total_Sales"].sum()

# ==============================
# SALES ANALYSIS REPORT
# ==============================

print("\n========== SALES ANALYSIS REPORT ==========")

print(f"\nTotal Revenue         : ₹{total_revenue:,}")

print(f"Average Sales         : ₹{average_sales:,.2f}")

print(f"Highest Sale          : ₹{highest_sale:,}")

print(f"Lowest Sale           : ₹{lowest_sale:,}")

print(f"Total Quantity Sold   : {total_quantity}")

print(f"Unique Products Sold  : {unique_products}")

print(f"Best Selling Product  : {best_product}")

print("\nSales by Region")
print("-" * 35)

for region, sales in sales_by_region.items():
    print(f"{region:<10} : ₹{sales:,}")

# ==============================
# BUSINESS INSIGHTS
# ==============================

highest_region = sales_by_region.idxmax()
highest_region_sales = sales_by_region.max()

print("\n===== BUSINESS INSIGHTS =====")

print(f"• Total Revenue Generated : ₹{total_revenue:,}")

print(f"• Best Selling Product    : {best_product}")

print(f"• Highest Revenue Region  : {highest_region} (₹{highest_region_sales:,})")

print(f"• Average Sales           : ₹{average_sales:,.2f}")

print("\nAnalysis Completed Successfully! ✅")

print("\n========== END OF REPORT ==========")