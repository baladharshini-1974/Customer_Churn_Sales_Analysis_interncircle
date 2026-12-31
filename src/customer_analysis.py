def customer_analysis(df):

    customers = df.groupby(
        'CustomerID'
    ).agg({

        'Revenue': 'sum',

        'OrderID': 'nunique',

        'OrderDate': 'max'

    })

    customers.columns = [
        'Total_Revenue',
        'Total_Orders',
        'Last_Purchase'
    ]

    # Customer segmentation
    customers['Segment'] = 'Medium Value'

    customers.loc[
        customers['Total_Revenue'] >=
        customers['Total_Revenue'].quantile(0.75),
        'Segment'
    ] = 'High Value'

    customers.loc[
        customers['Total_Revenue'] <
        customers['Total_Revenue'].quantile(0.25),
        'Segment'
    ] = 'Low Value'

    # Calculate inactivity
    reference_date = df['OrderDate'].max()

    customers['Days_Inactive'] = (
        reference_date -
        customers['Last_Purchase']
    ).dt.days

    # Simple inactivity-based churn indicator
    customers['Status'] = customers[
        'Days_Inactive'
    ].apply(
        lambda x: 'Inactive' if x > 90 else 'Active'
    )

    print("\nCustomer Segmentation:")
    print(customers['Segment'].value_counts())

    print("\nCustomer Status:")
    print(customers['Status'].value_counts())

    return customers