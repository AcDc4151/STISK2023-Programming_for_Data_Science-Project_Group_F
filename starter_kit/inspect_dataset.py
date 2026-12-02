
import pandas as pd

# Direct CSV link from DOSM
url = "https://storage.dosm.gov.my/labour/formal_wages.csv"

# Read the dataset
df = pd.read_csv(url)

# 1. Display dataset dimensions
print("Dataset shape:", df.shape)

# 2. Display column names
print("\nColumn names:")
print(df.columns.tolist())

# 3. Display first five rows
print("\nFirst five rows:")
print(df.head())

# 4. Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# 5. Check duplicate rows
print("\nDuplicate rows:", df.duplicated().sum())

# 6. Check data types
print("\nData types:")
print(df.dtypes)

# 7. Display basic statistics
print("\nBasic statistics:")
print(df.describe(include="all"))
