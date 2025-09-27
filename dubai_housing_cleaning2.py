# 🏙 Dubai Housing Dataset Cleaning & Enrichment
# LabMentix Internship - Week 2
# Author: Yashvi Verma ❤

import pandas as pd
import numpy as np
import os

# ======================
# 📂 File Paths
# ======================
RAW_DATA_PATH = "housing_price_dataset.csv"

# Create automatic output folder called 'my_result'
OUTPUT_DIR = "my_result"
os.makedirs(OUTPUT_DIR, exist_ok=True)

OUTPUT_DATA_PATH = os.path.join(OUTPUT_DIR, "dubai_housing_enriched.csv")

# ======================
# 🟢 Step 1: Load Dataset
# ======================
df = pd.read_csv(RAW_DATA_PATH)
print("Initial Shape:", df.shape)
print(df.head())

# ======================
# 🟢 Step 2: Normalize Column Names
# ======================
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "").str.replace("-", "")

# ======================
# 🟢 Step 3: Data Cleaning
# ======================
def to_numeric(s):
    """Convert messy column values into clean numeric form"""
    s = s.astype(str).str.replace(r'[^0-9.\-]', '', regex=True)
    s = s.replace(['', 'nan', 'None'], np.nan)
    return pd.to_numeric(s, errors='coerce')

# Convert numeric fields
if "price" in df.columns:
    df["price"] = to_numeric(df["price"])

if "size" in df.columns:
    df["size_sqft"] = to_numeric(df["size"])
elif "squarefeet" in df.columns:
    df["size_sqft"] = to_numeric(df["squarefeet"])

if "bedrooms" in df.columns:
    df["bedrooms"] = pd.to_numeric(df["bedrooms"], errors="coerce")

if "bathrooms" in df.columns:
    df["bathrooms"] = pd.to_numeric(df["bathrooms"], errors="coerce")

# Standardize categorical fields
if "location" in df.columns:
    df["location"] = df["location"].astype(str).str.strip()
else:
    df["location"] = "Unknown"

if "property_type" in df.columns:
    df["property_type"] = df["property_type"].fillna("Unknown")

if "developer" in df.columns:
    df["developer"] = df["developer"].fillna("Unknown")

if "furnishing_status" in df.columns:
    df["furnishing_status"] = df["furnishing_status"].fillna("Unknown")

# ======================
# 🟢 Step 4: Remove Duplicates & Invalid Rows
# ======================
df = df.drop_duplicates()
df = df[(df["price"] > 0) & (df["size_sqft"] > 0)]

# Fill missing bedrooms/bathrooms with median values
if "bedrooms" in df.columns and df["bedrooms"].isna().any():
    df["bedrooms"] = df["bedrooms"].fillna(df["bedrooms"].median()).astype(int)

if "bathrooms" in df.columns and df["bathrooms"].isna().any():
    df["bathrooms"] = df["bathrooms"].fillna(df["bathrooms"].median()).astype(int)

# ======================
# 🟢 Step 5: Feature Engineering
# ======================
# Price per Sqft
df["price_per_sqft"] = df["price"] / df["size_sqft"]

# Property Age
if "year_built" in df.columns:
    df["year_built"] = pd.to_numeric(df["year_built"], errors="coerce")
    df["property_age"] = 2025 - df["year_built"]

# Listing Category
try:
    df["listing_category"] = pd.qcut(df["price"], q=3, labels=["Budget", "Mid-Range", "High-End"])
except:
    bins = np.quantile(df["price"].dropna(), [0, 0.33, 0.66, 1.0])
    df["listing_category"] = pd.cut(df["price"], bins=bins, labels=["Budget", "Mid-Range", "High-End"], include_lowest=True)

# ======================
# 🟢 Step 6: Summary KPIs
# ======================
print("\n=== Summary ===")
print("Total Listings:", len(df))
print("Average Price:", round(df["price"].mean(), 2))
print("Average Size:", round(df["size_sqft"].mean(), 2))
print("Average Price/Sqft:", round(df["price_per_sqft"].mean(), 2))
print("Highest Price:", df["price"].max())

# ======================
# 🟢 Step 7: Save Final Dataset in my_result folder
# ======================
df.to_csv(OUTPUT_DATA_PATH, index=False, encoding="utf-8-sig")

print(f"\n✅ Cleaned & enriched dataset saved at: {os.path.abspath(OUTPUT_DATA_PATH)}")