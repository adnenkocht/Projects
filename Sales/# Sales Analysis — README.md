# Sales Analysis — README

This repository contains a small analysis script (Final AI refined.py) that reads `sales.csv`, produces two charts, and helps surface basic business insights.

## How to run (Windows)
1. Open VS Code integrated terminal (Ctrl+`).
3. Install dependencies:
   - python -m pip install --upgrade pip
   - python -m pip install pandas matplotlib
4. Run the script:
   - python "c:\Users\adnen\OneDrive\Bureau\Projects\Sales\Final AI refined.py"
5. Charts will open in interactive windows. Close them to finish execution.

## Charts produced
1. Monthly Revenue (line chart)
   - X: Month (month start timestamp)
   - Y: Revenue (sum per month)

2. Top 5 Products (bar chart)
   - X: Product
   - Y: Total Revenue (top 5 by revenue)

## Key insights to look for
- Trend and seasonality
  - Rising trend: consistent month-over-month growth suggests successful demand, marketing, or pricing strategies.
  - Declining trend: investigate changes in acquisition, fulfillment issues, product availability, or pricing.
  - Seasonality: repeated peaks (same months each year) indicate seasonal demand — plan inventory and promotions accordingly.

- Volatility and outliers
  - Large single-month spikes or drops may indicate promotions, one-time bulk orders, returns, or data errors. Validate by inspecting raw rows for those months.

- Concentration of revenue
  - The Top 5 Products chart shows which products drive most revenue. If a few products represent a large share (>50%), the business is concentrated and may risk revenue if those products underperform.
  - If revenue is spread across many products, investigate opportunities to upsell high-margin items.

## Suggested next actions
- Investigate months with large deviations: open `sales.csv` and filter by those dates to find causes (promotions, refunds, data errors).
- Compute product-level metrics: units sold, average order value, margin (if cost data available).
- Add a simple CSV summary output (monthly totals, top product list) if you need a file-based report.
- If seasonal patterns exist, plan inventory and marketing around peak months.

## Data quality & limitations
- Script expects columns: `Date`, `Revenue`, `Product`. Rows with missing/invalid values for these fields are dropped.
- Dates are parsed with `pandas.to_datetime(..., errors='coerce')` — invalid dates become NaT and are removed.
- Revenue is converted to numeric; non-numeric entries become NaN and are removed.
- No smoothing or statistical forecasting is applied — charts are raw aggregates.

## Quick checks (one-liners)
- Total revenue:
  - df['Revenue'].sum()
- Monthly totals:
  - df.groupby(df['Date'].dt.to_period('M'))['Revenue'].sum()
- Top products with share:
  - top = df.groupby('Product')['Revenue'].sum().sort_values(ascending=False); top / top.sum()

## Next improvements
- Save generated charts to PNG automatically.
- Add simple CLI flags (file path, top N, save outputs).
- Add basic forecasting (moving averages) or YOY comparisons.

End of README.