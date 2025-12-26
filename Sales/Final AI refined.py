# ...existing code...
import pandas as pd
import matplotlib.pyplot as plt

# Read data
try:
    df = pd.read_csv("sales.csv")
except Exception as e:
    print("Failed to read sales.csv:", e)
    raise

# Basic validation and cleanup
required = {"Date", "Revenue", "Product"}
if not required.issubset(df.columns):
    missing = required - set(df.columns)
    raise SystemExit(f"Missing required columns: {', '.join(missing)}")

df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df['Revenue'] = pd.to_numeric(df['Revenue'], errors='coerce')
df = df.dropna(subset=['Date', 'Revenue', 'Product']).copy()

# Use month start (timestamp) so plots order correctly
df['Month'] = df['Date'].dt.to_period('M').dt.to_timestamp()

# Monthly Revenue
monthly_sales = df.groupby('Month', as_index=True)['Revenue'].sum().sort_index()
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(monthly_sales.index, monthly_sales.values, marker='o', linestyle='-')
ax.set_title('Monthly Revenue')
ax.set_xlabel('Month')
ax.set_ylabel('Revenue')
fig.autofmt_xdate()
plt.tight_layout()
plt.show()
plt.close(fig)

# Top 5 Products
top_n = 5
top_products = df.groupby('Product')['Revenue'].sum().sort_values(ascending=False).head(top_n)
fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(top_products.index, top_products.values, color='tab:blue')
ax.set_title(f'Top {top_n} Products by Revenue')
ax.set_xlabel('Product')
ax.set_ylabel('Revenue')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()
plt.close(fig)
# ...existing code...