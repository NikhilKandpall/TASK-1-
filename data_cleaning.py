
import pandas as pd

# Load dataset
df = pd.read_csv("marketing_campaign.csv", sep="\t")

# Display first 5 rows
print("\nFirst 5 Rows:")
print(df.head())

# Display last 5 rows
print("\nLast 5 Rows:")
print(df.tail())

# Display dataset shape
print("\nDataset Shape:")
print(df.shape)

# Display column names
print("\nColumn Names:")
print(df.columns.tolist())

# Dataset information
print("\nDataset Information:")
df.info()

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# STEP 3: MISSING VALUE DETECTION

print("\n========== MISSING VALUE ANALYSIS ==========")

# Count missing values in each column
print("\nMissing values in each column:")
print(df.isnull().sum())

# Count total missing values
total_missing = df.isnull().sum().sum()
print("\nTotal missing values:", total_missing)

# Calculate missing value percentage
print("\nMissing value percentage:")
print((df.isnull().mean() * 100).round(2))

# Display only columns containing missing values
print("\nColumns with missing values:")
print(df.isnull().sum()[df.isnull().sum() > 0])
# STEP 4: HANDLE MISSING VALUES

median_income = df["Income"].median()

df["Income"] = df["Income"].fillna(median_income)

print("Missing values after cleaning:")
print(df.isnull().sum().sum())

# =====================================
# STEP 3: MISSING VALUE DETECTION
# =====================================

print("\n========== MISSING VALUE ANALYSIS ==========")

# Count missing values in each column
print("\nMissing values in each column:")
print(df.isnull().sum())

# Calculate total missing values
total_missing = df.isnull().sum().sum()
print("\nTotal missing values:", total_missing)

# Calculate missing value percentage
print("\nMissing value percentage:")
print((df.isnull().mean() * 100).round(2))

# Display columns containing missing values
print("\nColumns with missing values:")

print(df.isnull().sum()[df.isnull().sum() > 0])
# =====================================
# STEP 4: DUPLICATE VALUE DETECTION
# =====================================

print("\n========== DUPLICATE VALUE ANALYSIS ==========")

# Count duplicate rows
print("\nDuplicate rows before cleaning:")
print(df.duplicated().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Check duplicates after cleaning
print("\nDuplicate rows after cleaning:")
print(df.duplicated().sum())

# Display updated dataset shape
print("\nUpdated dataset shape:")
print(df.shape)
# =====================================
# STEP 5: TEXT STANDARDIZATION
# =====================================

print("\n========== TEXT VALUE ANALYSIS ==========")

print("\nUnique Education values:")
print(df["Education"].unique())

print("\nUnique Marital Status values:")
print(df["Marital_Status"].unique())
# =====================================
# STEP 6: STANDARDIZE TEXT VALUES
# =====================================

# Remove extra spaces from text columns
df["Education"] = df["Education"].str.strip()
df["Marital_Status"] = df["Marital_Status"].str.strip()

print("\n========== TEXT CLEANING RESULTS ==========")

print("\nEducation values after cleaning:")
print(df["Education"].unique())

print("\nMarital Status values after cleaning:")
print(df["Marital_Status"].unique())
# =====================================
# STEP 7: DATE FORMAT INSPECTION
# =====================================

print("\n========== DATE FORMAT ANALYSIS ==========")

print("\nFirst 10 date values:")
print(df["Dt_Customer"].head(10))

print("\nDate column data type before conversion:")
print(df["Dt_Customer"].dtype)
# =====================================
# STEP 8: DATE FORMAT CONVERSION
# =====================================

df["Dt_Customer"] = pd.to_datetime(
    df["Dt_Customer"],
    format="%d-%m-%Y"
)

print("\n========== DATE CONVERSION RESULTS ==========")

print("\nFirst 10 dates after conversion:")
print(df["Dt_Customer"].head(10))

print("\nDate column data type after conversion:")
print(df["Dt_Customer"].dtype)
# =====================================
# STEP 9: CLEAN COLUMN NAMES
# =====================================

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

print("\n========== CLEANED COLUMN NAMES ==========")

print(df.columns.tolist())
# =====================================
# STEP 10: DATA TYPE VALIDATION
# =====================================

print("\n========== FINAL DATA TYPE VALIDATION ==========")

print("\nColumn data types:")
print(df.dtypes)

print("\nDataset information after cleaning:")
df.info()

print("\nMissing values after all cleaning:")
print(df.isnull().sum().sum())
# =====================================
# STEP 11: SAVE CLEANED DATASET
# =====================================

import os

os.makedirs("cleaned_data", exist_ok=True)

df.to_csv(
    "cleaned_data/marketing_campaign_cleaned.csv",
    index=False
)

print("\n========== DATASET SAVED ==========")
print("Cleaned dataset saved successfully!")
print("Location: cleaned_data/marketing_campaign_cleaned.csv")