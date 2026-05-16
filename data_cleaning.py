import pandas as pd


# Load dataset
df = pd.read_csv("messy_customers.csv")

print("\nOriginal Dataset")
print(df)

print("\nDataset Info")
print(df.info())


# Remove duplicate rows
df = df.drop_duplicates()


# Remove extra spaces from column names
df.columns = df.columns.str.strip()


# Clean text columns
df["name"] = df["name"].str.strip()

df["region"] = (
    df["region"]
    .str.strip()
    .str.lower()
    .replace({
        "south": "South",
        "north": "North",
        "west": "West",
        "east": "East"
    })
)


# Handle missing purchase_amount values
df["purchase_amount"] = pd.to_numeric(
    df["purchase_amount"],
    errors="coerce"
)

median_value = df["purchase_amount"].median()

df["purchase_amount"] = df["purchase_amount"].fillna(median_value)


# Handle missing emails
df["email"] = df["email"].fillna("not_provided@example.com")


# Convert signup_date to datetime
df["signup_date"] = pd.to_datetime(
    df["signup_date"],
    errors="coerce"
)


# Remove rows with invalid dates
df = df.dropna(subset=["signup_date"])


# Final cleaned dataset
print("\nCleaned Dataset")
print(df)

print("\nMissing Values")
print(df.isnull().sum())


# Save cleaned dataset
df.to_csv("cleaned_customers.csv", index=False)

print("\nCleaned dataset saved as cleaned_customers.csv")