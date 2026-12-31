import pandas as pd

# Dataset location
file_path = "dataset/online_retail_II.xlsx"

# Read Excel dataset
df = pd.read_excel(
    file_path,
    sheet_name="Year 2009-2010"
)

# Display first 5 records
print(df.head())

# Display column names
print(df.columns)

# Display dataset information
print(df.info())

# Display number of rows and columns
print(df.shape)