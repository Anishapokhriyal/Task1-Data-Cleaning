import pandas as pd

# Load dataset
df = pd.read_csv("data/netflix_titles.csv")

# Display first rows
print(df.head())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing values
df['director'] = df['director'].fillna('Unknown')
df['cast'] = df['cast'].fillna('Not Available')
df['country'] = df['country'].fillna('Unknown')

# Remove duplicates
df = df.drop_duplicates()

# Standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Convert date column
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

# Check data types
print("\nData Types:")
print(df.dtypes)

# Save cleaned dataset
df.to_csv("cleaned_data/cleaned_netflix_data.csv", index=False)

print("\nData cleaning completed successfully!")