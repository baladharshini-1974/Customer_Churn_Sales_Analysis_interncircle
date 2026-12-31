import matplotlib.pyplot as plt
import os


def create_visualizations(
    monthly_revenue,
    quarterly_revenue,
    product_revenue,
    customers,
    top_customers
):

    os.makedirs('output/charts', exist_ok=True)

    # 1. Monthly Revenue Trend
    plt.figure(figsize=(12, 6))

    monthly_revenue['Revenue'].plot(
        marker='o'
    )

    plt.title('Monthly Revenue Trend')

    plt.xlabel('Month')

    plt.ylabel('Revenue')

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig(
        'output/charts/monthly_revenue.png'
    )

    plt.close()

    # 2. Quarterly Revenue
    plt.figure(figsize=(10, 6))

    quarterly_revenue['Revenue'].plot(
        kind='bar'
    )

    plt.title('Quarterly Revenue')

    plt.xlabel('Year and Quarter')

    plt.ylabel('Revenue')

    plt.tight_layout()

    plt.savefig(
        'output/charts/quarterly_revenue.png'
    )

    plt.close()

    # 3. Top 10 Products
    plt.figure(figsize=(12, 6))

    product_revenue.head(10)['Revenue'].plot(
        kind='bar'
    )

    plt.title('Top 10 Revenue Generating Products')

    plt.xlabel('Product')

    plt.ylabel('Revenue')

    plt.xticks(rotation=45, ha='right')

    plt.tight_layout()

    plt.savefig(
        'output/charts/top_products.png'
    )

    plt.close()

    # 4. Customer Segmentation
    plt.figure(figsize=(8, 8))

    customers['Segment'].value_counts().plot(
        kind='pie',
        autopct='%1.1f%%'
    )

    plt.title('Customer Segmentation')

    plt.ylabel('')

    plt.savefig(
        'output/charts/customer_segments.png'
    )

    plt.close()

    # 5. Top 10 Customers
    plt.figure(figsize=(12, 6))

    top_customers['Total_Revenue'].plot(
        kind='bar'
    )

    plt.title('Top 10 Customers by Revenue')

    plt.xlabel('Customer ID')

    plt.ylabel('Total Revenue')

    plt.tight_layout()

    plt.savefig(
        'output/charts/top_customers.png'
    )

    plt.close()

    # 6. Customer Activity
    plt.figure(figsize=(8, 8))

    customers['Status'].value_counts().plot(
        kind='pie',
        autopct='%1.1f%%'
    )

    plt.title('Customer Activity Status')

    plt.ylabel('')

    plt.savefig(
        'output/charts/customer_activity.png'
    )

    plt.close()

    print("\nAll Visualizations Created Successfully!")