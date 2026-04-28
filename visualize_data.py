import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create a folder to save the charts
os.makedirs('visualizations', exist_ok=True)

# 1. Load the data
print("Loading data...")
try:
    df = pd.read_csv('data/madhav_orders.csv')
    df['Order_Date'] = pd.to_datetime(df['Order_Date'])
    df['Month'] = df['Order_Date'].dt.to_period('M')
except FileNotFoundError:
    print("Error: data/madhav_orders.csv not found. Please run generate_data.py first!")
    exit()

# Set up the visual style
sns.set_theme(style="whitegrid")

# --- Chart 1: Monthly Sales Trend ---
print("Generating Monthly Sales Trend chart...")
plt.figure(figsize=(10, 5))
monthly_sales = df.groupby('Month')['Amount'].sum().reset_index()
monthly_sales['Month'] = monthly_sales['Month'].astype(str)
sns.lineplot(data=monthly_sales, x='Month', y='Amount', marker='o', color='b')
plt.title('Monthly Sales Trend', fontsize=16)
plt.xlabel('Month', fontsize=12)
plt.ylabel('Total Sales Amount (₹)', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('visualizations/1_monthly_sales_trend.png')
plt.close()

# --- Chart 2: Revenue Breakdown by Category ---
print("Generating Revenue Breakdown by Category chart...")
plt.figure(figsize=(8, 8))
category_sales = df.groupby('Category')['Amount'].sum()
plt.pie(category_sales, labels=category_sales.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette('pastel'))
plt.title('Revenue Breakdown by Category', fontsize=16)
plt.tight_layout()
plt.savefig('visualizations/2_revenue_by_category.png')
plt.close()

# --- Chart 3: Top 10 States by Sales ---
print("Generating Top States by Sales chart...")
plt.figure(figsize=(10, 6))
top_states = df.groupby('State')['Amount'].sum().sort_values(ascending=False)
sns.barplot(x=top_states.values, y=top_states.index, palette='viridis')
plt.title('Total Sales by State', fontsize=16)
plt.xlabel('Total Sales Amount (₹)', fontsize=12)
plt.ylabel('State', fontsize=12)
plt.tight_layout()
plt.savefig('visualizations/3_sales_by_state.png')
plt.close()

# --- Chart 4: Profit Margin by Sub-Category ---
print("Generating Profit by Sub-Category chart...")
plt.figure(figsize=(10, 6))
subcat_profit = df.groupby('Sub_Category')['Profit'].sum().sort_values(ascending=False)
sns.barplot(x=subcat_profit.values, y=subcat_profit.index, palette='coolwarm')
plt.title('Profit by Sub-Category', fontsize=16)
plt.xlabel('Total Profit (₹)', fontsize=12)
plt.ylabel('Sub-Category', fontsize=12)
plt.tight_layout()
plt.savefig('visualizations/4_profit_by_subcategory.png')
plt.close()

print("\nSuccess! All charts have been saved inside the 'visualizations' folder.")
