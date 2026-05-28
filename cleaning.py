import pandas as pd

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# Show first 5 rows
print(df.head())

# Dataset information
print(df.info())

# Check missing values
print(df.isnull().sum())

# Handle missing values
df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")

# Check duplicates
print(df.duplicated().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Standardize text values
df["country"] = df["country"].str.lower()

# Convert date format
df["date_added"] = pd.to_datetime(df["date_added"].str.strip(), errors='coerce')

# Rename column headers
df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(" ", "_")

# Check data types
print(df.dtypes)

# Save cleaned dataset
df.to_csv("cleaned_dataset.csv", index=False)

print("Data Cleaning Completed Successfully")