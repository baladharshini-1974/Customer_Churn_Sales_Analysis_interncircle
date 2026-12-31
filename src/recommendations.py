
import pandas as pd


def generate_recommendations(df):

    recommendations = []

    # Total revenue
    total_revenue = df["Revenue"].sum()

    recommendations.append(
        f"Total sales revenue: {total_revenue:,.2f}"
    )

    # Best selling product
    product_sales = (
        df.groupby("Description")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    recommendations.append(
        f"Top product: {product_sales.index[0]}"
    )

    # Best customer
    customer_sales = (
        df.groupby("Customer ID")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    recommendations.append(
        f"Top customer ID: {customer_sales.index[0]}"
    )

    # Country analysis
    country_sales = (
        df.groupby("Country")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    recommendations.append(
        f"Top country: {country_sales.index[0]}"
    )

    # Customer recency analysis
    df = df.copy()
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    latest_date = df["InvoiceDate"].max()

    customer_recency = (
        df.groupby("Customer ID")["InvoiceDate"]
        .max()
        .apply(lambda date: (latest_date - date).days)
    )

    inactive = (customer_recency > 90).sum()

    recommendations.append(
        f"Customers inactive for over 90 days: {inactive}"
    )

    recommendations.append(
        "Recommendation: Offer personalized promotions "
        "to customers who have not purchased recently."
    )

    recommendations.append(
        "Recommendation: Maintain sufficient stock "
        "of high-revenue products."
    )

    recommendations.append(
        "Recommendation: Reward high-value customers "
        "with loyalty benefits."
    )

    return recommendations
