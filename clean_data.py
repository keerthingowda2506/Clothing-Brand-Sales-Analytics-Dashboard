
import pandas as pd

# Load original dataset
df = pd.read_csv("Snitch_Fashion_Sales_Uncleaned.csv.csv")

# Convert Order_Date into proper datetime format
df["Order_Date"] = pd.to_datetime(
    df["Order_Date"],
    format="%d-%m-%Y",
    errors="coerce"
)

# Standardize city names
city_mapping = {
    "bengaluru": "Bangalore",
    "hyderbad": "Hyderabad",
    "hyd": "Hyderabad"
}

df["City"] = df["City"].str.strip()
df["City"] = df["City"].str.lower().replace(city_mapping)

# Convert city names to title case
df["City"] = df["City"].str.title()

# Fill missing customer segments with Unknown
df["Segment"] = df["Segment"].fillna("Unknown")

# Mark invalid discounts
df["Invalid_Discount"] = (
    (df["Discount_%"] < 0) |
    (df["Discount_%"] > 1)
)

# Mark negative units sold
df["Negative_Units"] = df["Units_Sold"] < 0

# Mark zero sales
df["Zero_Sales"] = df["Sales_Amount"] == 0

# Save cleaned dataset
df.to_csv("cleaned_clothing_sales.csv", index=False)

print("DATA CLEANING COMPLETED!")
print("Original records:", len(df))
print("Missing dates:", df["Order_Date"].isna().sum())
print("Missing segments:", df["Segment"].isna().sum())
print("Invalid discounts:", df["Invalid_Discount"].sum())
print("Negative units:", df["Negative_Units"].sum())
print("Zero sales:", df["Zero_Sales"].sum())
print("Cleaned dataset saved successfully!")
