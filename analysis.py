import pandas as pd
import matplotlib.pyplot as plt

# ==============================
# 1. LOAD DATA
# ==============================
df = pd.read_csv("C:/Users/pulig/OneDrive/Desktop/FUTURE_DS_03/product_data.csv")

# ==============================
# 2. DATA PREPARATION
# ==============================
df['Revenue'] = df['Units_Sold'] * df['Price']
df['Profit'] = (df['Price'] - df['Cost']) * df['Units_Sold']

# ==============================
# 3. TOP PRODUCTS BY SALES
# ==============================
top_products = df.sort_values(by='Units_Sold', ascending=False)

print("Top Products:\n", top_products[['Product_Name','Units_Sold']])

plt.figure()
top_products.head(5).set_index('Product_Name')['Units_Sold'].plot(kind='bar')
plt.title("Top Selling Products")
plt.tight_layout()
plt.savefig("top_products.png")
plt.show()

# ==============================
# 4. CATEGORY PERFORMANCE
# ==============================
category_sales = df.groupby('Category')['Revenue'].sum()

print("\nCategory Revenue:\n", category_sales)

plt.figure()
category_sales.plot(kind='bar')
plt.title("Revenue by Category")
plt.tight_layout()
plt.savefig("category_revenue.png")
plt.show()

# ==============================
# 5. REGION PERFORMANCE
# ==============================
region_sales = df.groupby('Region')['Revenue'].sum()

print("\nRegion Revenue:\n", region_sales)

plt.figure()
region_sales.plot(kind='bar')
plt.title("Revenue by Region")
plt.tight_layout()
plt.savefig("region_revenue.png")
plt.show()

# ==============================
# 6. LOW STOCK PRODUCTS
# ==============================
low_stock = df[df['Stock_Quantity'] < 50]

print("\nLow Stock Products:\n", low_stock[['Product_Name','Stock_Quantity']])

# ==============================
# 7. HIGH PROFIT PRODUCTS
# ==============================
high_profit = df.sort_values(by='Profit', ascending=False)

print("\nHigh Profit Products:\n", high_profit[['Product_Name','Profit']])

# ==============================
# 8. SAVE DATA
# ==============================
df.to_csv("processed_product_data.csv", index=False)