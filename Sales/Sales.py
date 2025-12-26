# ...existing code...
import pandas as pd
import matplotlib.pyplot as plt

# Read data
df = pd.read_csv("sales.csv")

# Basic validation and cleanup
df = df.dropna(subset=['Date', 'Revenue', 'Product']).copy()



# Monthly Revenue
monthly_sales = df.groupby('Month', as_index=True)['Revenue'].sum().sort_index()
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(monthly_sales.index, monthly_sales.values, marker='o', linestyle='-')
ax.set_title('Monthly Revenue')
ax.set_xlabel('Month')
ax.set_ylabel('Revenue')
plt.show()


# Top 5 Products
top_n = 5
top_products = df.groupby('Product')['Revenue'].sum().sort_values(ascending=False).head(top_n)
fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(top_products.index, top_products.values, color='tab:blue')
ax.set_title(f'Top {top_n} Products by Revenue')
ax.set_xlabel('Product')
ax.set_ylabel('Revenue')
plt.show()