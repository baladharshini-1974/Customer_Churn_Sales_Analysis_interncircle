
import pandas as pd


def sales_analysis(df):

    print("\n========== SALES ANALYSIS ==========")

    # 1. Total Revenue
    total_revenue = df['Revenue'].sum()

    print("\nTotal Revenue:",
          round(total_revenue, 2))

    # 2. Total Invoices
    total_invoices = df['Invoice'].nunique()

    print("Total Invoices:", total_invoices)

    # 3. Total Customers
    total_customers = df['Customer ID'].nunique()

    print("Total Customers:", total_customers)

    # 4. Unique Products
    total_products = df['StockCode'].nunique()

    print("Unique Products:", total_products)

    # 5. Net Quantity
    total_quantity = df['Quantity'].sum()

    print("Net Quantity Sold:", total_quantity)

    # 6. Average Invoice Value
    invoice_revenue = df.groupby(
        'Invoice'
    )['Revenue'].sum()

    average_order_value = invoice_revenue.mean()

    print("Average Invoice Value:",
          round(average_order_value, 2))

    # 7. Top 10 Selling Products
    # Consider positive sales only
    sales_df = df[df['Quantity'] > 0]

    top_products = (
        sales_df.groupby('Description')['Quantity']
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    print("\nTop 10 Selling Products:")
    print(top_products)

    # 8. Top 10 Revenue Generating Products
    top_revenue_products = (
        df.groupby('Description')['Revenue']
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    print("\nTop 10 Revenue Products:")
    print(top_revenue_products)

    # 9. Country-wise Revenue
    country_revenue = (
        df.groupby('Country')['Revenue']
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    print("\nTop 10 Countries by Revenue:")
    print(country_revenue)

    # 10. Return results
    return (
        top_products,
        top_revenue_products
    )
