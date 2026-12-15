import pandas as pd

# Load the raw data
df = pd.read_csv("weather_raw.csv")

print("Before cleaning:")
print(df)
print(df.isnull().sum())

# Remove missing values and duplicates
df = df.dropna()
df = df.drop_duplicates()

# Convert temperature and wind speed to numbers
df["Temperature"] = df["Temperature"].str.replace("°F", "").str.strip()
df["Temperature"] = pd.to_numeric(df["Temperature"], errors="coerce")

df["Wind"] = df["Wind"].str.replace("mph", "").str.strip()
df["Wind"] = pd.to_numeric(df["Wind"], errors="coerce")

# Remove invalid values
df = df.dropna()

# Display cleaned data
print("After cleaning:")
print(df)

# Calculate average temperature by country
print(df.groupby("Country")["Temperature"].mean())

# Save cleaned data
df.to_csv("weather_clean.csv", index=False)