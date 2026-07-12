import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# -------------------------------------------------------------------
# STEP 1: Clean the dataset with Pandas
# -------------------------------------------------------------------
def get_and_clean_data():
    # Creating a mock e-commerce dataset for this example
    raw_data = {
        'OrderID':,
        'Product': ['Laptop', 'Mouse', 'Monitor', 'Mouse', 'Laptop', 'Keyboard', None],
        'Category': ['Electronics', 'Electronics', 'Electronics', 'Electronics', 'Electronics', 'Electronics', 'Electronics'],
        'Price':,
        'Quantity': [1, 2, np.nan, 1, 2, 3, 1], # Simulated missing data
        'OrderDate': ['2026-01-10', '2026-01-11', '2026-01-11', '2026-01-12', '2026-01-13', '2026-01-14', '2026-01-15']
    }
    df = pd.DataFrame(raw_data)
    
    # 1. Fill missing quantities with the standard default of 1
    df['Quantity'] = df['Quantity'].fillna(1).astype(int)
    
    # 2. Drop rows where the crucial Product name is missing
    df = df.dropna(subset=['Product'])
    
    # 3. Convert date column to proper datetime format
    df['OrderDate'] = pd.to_datetime(df['OrderDate'])
    
    # 4. Feature engineering: Calculate total sales revenue per order row
    df['TotalSales'] = df['Price'] * df['Quantity']
    
    return df

# -------------------------------------------------------------------
# STEP 2: Analyze the key trends with NumPy
# -------------------------------------------------------------------
def analyze_trends(df):
    print("--- E-COMMERCE SALES INSIGHTS REPORT ---")
    
    # Extract underlying numpy arrays for high-performance statistical metrics
    sales_array = df['TotalSales'].to_numpy()
    quantity_array = df['Quantity'].to_numpy()
    
    # Calculate key metrics using NumPy operations
    total_revenue = np.sum(sales_array)
    average_order_value = np.mean(sales_array)
    total_items_sold = np.sum(quantity_array)
    
    print(f"Total Revenue Generated: ${total_revenue:,.2f}")
    print(f"Average Order Value:     ${average_order_value:,.2f}")
    print(f"Total Items Sold:        {total_items_sold} units")
    print("-" * 40)

# -------------------------------------------------------------------
# STEP 3: Generate visual insights with Seaborn
# -------------------------------------------------------------------
def generate_visualizations(df):
    # Set high-quality styling theme
    sns.set_theme(style="whitegrid")
    
    # Initialize a 1x2 plotting layout dashboard
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Visual 1: Total Revenue broken down by Product
    product_sales = df.groupby('Product')['TotalSales'].sum().reset_index()
    sns.barplot(
        data=product_sales, 
        x='Product', 
        y='TotalSales', 
        ax=axes[0], 
        palette='Blues_d'
    )
    axes[0].set_title('Total Revenue Breakdown by Product')
    axes[0].set_ylabel('Revenue ($)')
    
    # Visual 2: Daily sales progression timeline trend
    daily_sales = df.groupby('OrderDate')['TotalSales'].sum().reset_index()
    sns.lineplot(
        data=daily_sales, 
        x='OrderDate', 
        y='TotalSales', 
        ax=axes[1], 
        marker='o', 
        color='teal'
    )
    axes[1].set_title('Daily Revenue Timeline Trend')
    axes[1].set_ylabel('Revenue ($)')
    axes[1].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.savefig('sales_insights_dashboard.png', dpi=300)
    print("Dashboard visualization successfully saved as 'sales_insights_dashboard.png'")
    plt.show()

# Execution entry point
if __name__ == "__main__":
    cleaned_df = get_and_clean_data()
    analyze_trends(cleaned_df)
    generate_visualizations(cleaned_df)
