import pandas as pd

def feature_engineering(df):

    # Convert order date
    df['OrderDate'] = pd.to_datetime(
        df['OrderDate']
    )

    # Extract date features
    df['Year'] = df['OrderDate'].dt.year

    df['Month'] = df['OrderDate'].dt.month

    df['Month_Name'] = (
        df['OrderDate'].dt.month_name()
    )

    df['Quarter'] = (
        df['OrderDate'].dt.quarter
    )

    df['Day'] = df['OrderDate'].dt.day

    df['Day_Name'] = (
        df['OrderDate'].dt.day_name()
    )

    df['YearMonth'] = (
        df['OrderDate'].dt.to_period('M')
    )

    # Calculate revenue
    df['Revenue'] = (
        df['Quantity'] * df['UnitPrice']
    )

    print("Feature Engineering Completed!")

    return df