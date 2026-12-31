import pandas as pd
import os


def clean_data():

    # Step 1: Load both Excel sheets

    file_path = "dataset/online_retail_II.xlsx"

    sheet1 = pd.read_excel(
        file_path,
        sheet_name="Year 2009-2010"
    )

    sheet2 = pd.read_excel(
        file_path,
        sheet_name="Year 2010-2011"
    )

    # Step 2: Combine both sheets

    df = pd.concat(
        [sheet1, sheet2],
        ignore_index=True
    )

    print("Both sheets combined successfully!")

    print("Original dataset shape:", df.shape)

    # Step 3: Remove duplicate records

    df = df.drop_duplicates()

    # Step 4: Handle missing descriptions

    df['Description'] = (
        df['Description'].fillna('Unknown')
    )

    # Step 5: Convert columns into correct types

    df['InvoiceDate'] = pd.to_datetime(
        df['InvoiceDate'],
        errors='coerce'
    )

    df['Quantity'] = pd.to_numeric(
        df['Quantity'],
        errors='coerce'
    )

    df['Price'] = pd.to_numeric(
        df['Price'],
        errors='coerce'
    )

    # Step 6: Remove invalid dates

    df = df.dropna(
        subset=['InvoiceDate']
    )

    # Step 7: Remove invalid quantities and prices

    df = df.dropna(
        subset=['Quantity', 'Price']
    )

    df = df[
        (df['Quantity'] != 0) &
        (df['Price'] > 0)
    ]

    # Step 8: Calculate revenue

    df['Revenue'] = (
        df['Quantity'] * df['Price']
    )

    # Step 9: Create output folder

    os.makedirs(
        'output',
        exist_ok=True
    )

    # Step 10: Save cleaned dataset

    df.to_csv(
        'output/cleaned_data.csv',
        index=False
    )

    # Step 11: Display final information

    print("\nDATA CLEANING COMPLETED!")

    print("Final dataset shape:", df.shape)

    print("\nMissing Values:")

    print(df.isnull().sum())

    print("\nFirst Five Records:")

    print(df.head())

    return df


# Execute function

if __name__ == "__main__":

    clean_data()