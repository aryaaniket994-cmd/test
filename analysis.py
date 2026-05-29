"""
Beginner Data Analyst Project: Sales Analysis
This script analyzes sales data and generates insights
"""

import pandas as pd
import matplotlib.pyplot as plt

# ==================== 1. LOAD DATA ====================
print("=" * 50)
print("LOADING DATA...")
print("=" * 50)

# Read the CSV file
df = pd.read_csv('data/sales_data.csv')

# Display basic information
print("\nFirst 5 rows of data:")
print(df.head())

print("\nDataset shape (rows, columns):", df.shape)
print("\nData types:")
print(df.dtypes)

# ==================== 2. BASIC STATISTICS ====================
print("\n" + "=" * 50)
print("BASIC STATISTICS")
print("=" * 50)

print("\nTotal Sales: $" + str(df['Sales'].sum()))
print("Average Sale: $" + str(round(df['Sales'].mean(), 2)))
print("Total Quantity Sold:", df['Quantity'].sum())
print("Number of Transactions:", len(df))

# ==================== 3. SALES BY CATEGORY ====================
print("\n" + "=" * 50)
print("SALES BY CATEGORY")
print("=" * 50)

category_sales = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
print("\n", category_sales)

# ==================== 4. SALES BY PRODUCT ====================
print("\n" + "=" * 50)
print("SALES BY PRODUCT")
print("=" * 50)

product_sales = df.groupby('Product')['Sales'].sum().sort_values(ascending=False)
print("\n", product_sales.head(10))

# ==================== 5. SALES BY REGION ====================
print("\n" + "=" * 50)
print("SALES BY REGION")
print("=" * 50)

region_sales = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
print("\n", region_sales)

# ==================== 6. CREATE VISUALIZATIONS ====================
print("\n" + "=" * 50)
print("CREATING VISUALIZATIONS...")
print("=" * 50)

# Create a figure with multiple subplots
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Sales Analysis Dashboard', fontsize=16, fontweight='bold')

# Plot 1: Sales by Category
category_sales.plot(kind='bar', ax=axes[0, 0], color='skyblue')
axes[0, 0].set_title('Sales by Category')
axes[0, 0].set_ylabel('Sales ($)')
axes[0, 0].set_xlabel('Category')
axes[0, 0].tick_params(axis='x', rotation=45)

# Plot 2: Sales by Region
region_sales.plot(kind='bar', ax=axes[0, 1], color='lightcoral')
axes[0, 1].set_title('Sales by Region')
axes[0, 1].set_ylabel('Sales ($)')
axes[0, 1].set_xlabel('Region')
axes[0, 1].tick_params(axis='x', rotation=45)

# Plot 3: Top 10 Products
product_sales.head(10).plot(kind='barh', ax=axes[1, 0], color='lightgreen')
axes[1, 0].set_title('Top 10 Products by Sales')
axes[1, 0].set_xlabel('Sales ($)')

# Plot 4: Quantity Distribution
df['Category'].value_counts().plot(kind='pie', ax=axes[1, 1], autopct='%1.1f%%', colors=['gold', 'lightblue'])
axes[1, 1].set_title('Transactions by Category')
axes[1, 1].set_ylabel('')

plt.tight_layout()
plt.savefig('output/sales_analysis.png', dpi=300, bbox_inches='tight')
print("✓ Chart saved to: output/sales_analysis.png")

plt.show()

# ==================== 7. SUMMARY REPORT ====================
print("\n" + "=" * 50)
print("SUMMARY REPORT")
print("=" * 50)

print("\n📊 KEY INSIGHTS:")
print(f"  • Best performing category: {category_sales.idxmax()} (${category_sales.max()})")
print(f"  • Best selling product: {product_sales.idxmax()} (${product_sales.max()})")
print(f"  • Top region: {region_sales.idxmax()} (${region_sales.max()})")
print(f"  • Total Revenue: ${df['Sales'].sum()}")

print("\n" + "=" * 50)
print("ANALYSIS COMPLETE!")
print("=" * 50)
