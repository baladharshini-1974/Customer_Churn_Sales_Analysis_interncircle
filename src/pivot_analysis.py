
import pandas as pd


def pivot_analysis(df):

    # Make a copy to avoid changing the original dataset
    df = df.copy()

    # 1. Monthly Revenue Pivot
    monthly_revenue = pd.pivot_table(
        df,
        values='Revenue',
        index='YearMonth',
        aggfunc='sum'
    )

    monthly_revenue = monthly_revenue.sort_index()

    print("\nMonthly Revenue:")
    print(monthly_revenue)

    # 2. Quarterly Revenue Pivot
    quarterly_revenue = pd.pivot_table(
        df,
        values='Revenue',
        index=['Year', 'Quarter'],
        aggfunc='sum'
    )

    print("\nQuarterly Revenue:")
    print(quarterly_revenue)

    # 3. Product Revenue Pivot
    product_revenue = pd.pivot_table(
        df,
        values='Revenue',
        index='Description',
        aggfunc='sum'
    )

    product_revenue = product_revenue.sort_values(
        by='Revenue',
        ascending=False
    )

    print("\nProduct Revenue:")
    print(product_revenue.head(10))

    # 4. Customer Revenue Pivot
    customer_revenue = pd.pivot_table(
        df.dropna(subset=['Customer ID']),
        values='Revenue',
        index='Customer ID',
        aggfunc='sum'
    )

    customer_revenue = customer_revenue.sort_values(
        by='Revenue',
        ascending=False
    )

    print("\nCustomer Revenue:")
    print(customer_revenue.head(10))

    # 5. Monthly Growth Calculation
    monthly_revenue['Growth_Percentage'] = (
        monthly_revenue['Revenue'].pct_change() * 100
    )

    print("\nMonthly Growth:")
    print(monthly_revenue)

    # Return all four results
    return (
        monthly_revenue,
        quarterly_revenue,
        product_revenue,
        customer_revenue
    )
