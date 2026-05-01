import pandas as pd
import matplotlib.pyplot as plt
import os

# Create folder for saving charts
if not os.path.exists("charts"):
    os.makedirs("charts")

# Load dataset
df = pd.read_csv("train.csv")

# Convert date column
df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)

# -------------------------------
# 1. Sales by Category (Bar Chart)
# -------------------------------
category_sales = df.groupby("Category")["Sales"].sum()

plt.figure()
category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)

plt.savefig("charts/category_sales.png")  # ✅ SAVE
plt.show()


# -------------------------------
# 2. Sales by Region (Pie Chart)
# -------------------------------
region_sales = df.groupby("Region")["Sales"].sum()

plt.figure()
plt.pie(region_sales, labels=region_sales.index, autopct="%1.1f%%")
plt.title("Sales Distribution by Region")

plt.savefig("charts/region_sales.png")  # ✅ SAVE
plt.show()


# -------------------------------
# 3. Monthly Sales Trend
# -------------------------------
monthly_sales = df.groupby(df["Order Date"].dt.month)["Sales"].sum()

plt.figure()
monthly_sales.plot()
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.savefig("charts/monthly_sales.png")  # ✅ SAVE
plt.show()


# -------------------------------
# 4. Top 5 Products
# -------------------------------
top_products = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(5)

plt.figure()
top_products.plot(kind="bar")
plt.title("Top 5 Products by Sales")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.xticks(rotation=45)

plt.savefig("charts/top_products.png")  # ✅ SAVE
plt.show()