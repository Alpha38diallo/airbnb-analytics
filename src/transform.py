import pandas as pd

print("Loading dataset...")

df = pd.read_csv(
    "data/raw/Airbnb_Open_Data.csv",
    low_memory=False
)

print(f"Original shape: {df.shape}")

# -----------------------------
# Remove unnecessary columns
# -----------------------------
columns_to_drop = [
    "license",
    "house_rules"
]

df = df.drop(columns=columns_to_drop)

# -----------------------------
# Remove duplicates
# -----------------------------
duplicates = df.duplicated().sum()

df = df.drop_duplicates()

print(f"Removed duplicates: {duplicates}")

# -----------------------------
# Clean price column
# -----------------------------
df["price"] = (
    df["price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

df["price"] = pd.to_numeric(
    df["price"],
    errors="coerce"
)

# -----------------------------
# Clean service fee
# -----------------------------
df["service fee"] = (
    df["service fee"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

df["service fee"] = pd.to_numeric(
    df["service fee"],
    errors="coerce"
)

# -----------------------------
# Date conversion
# -----------------------------
df["last review"] = pd.to_datetime(
    df["last review"],
    errors="coerce"
)

# -----------------------------
# Missing values
# -----------------------------
df["reviews per month"] = (
    df["reviews per month"]
    .fillna(0)
)

# Numeric columns
numeric_cols = [
    "price",
    "service fee",
    "minimum nights",
    "number of reviews",
    "review rate number",
    "calculated host listings count",
    "availability 365",
    "Construction year"
]

for col in numeric_cols:
    df[col] = df[col].fillna(df[col].median())

# Categorical columns
categorical_cols = [
    "NAME",
    "host name",
    "country",
    "country code",
    "host_identity_verified",
    "room type",
    "neighbourhood group",
    "neighbourhood",
    "cancellation_policy"
]

for col in categorical_cols:
    df[col] = df[col].fillna("Unknown")

# -----------------------------
# Remove invalid coordinates
# -----------------------------
df = df.dropna(
    subset=["lat", "long"]
)

# -----------------------------
# Remove invalid availability values
# -----------------------------
df = df[
    (df["availability 365"] >= 0)
    & (df["availability 365"] <= 365)
]

# -----------------------------
# Save cleaned file
# -----------------------------
output_path = "data/processed/airbnb_cleaned.csv"

df.to_csv(
    output_path,
    index=False
)

print("\nDataset cleaned successfully!")
print(f"Final shape: {df.shape}")
print(f"Saved to: {output_path}")