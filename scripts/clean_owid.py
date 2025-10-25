import pandas as pd

# Load the CSV
df = pd.read_csv("data/owid_covid.csv")

# Keep only useful columns
df = df[["iso_code", "continent", "location", "date", "total_cases", "new_cases", "total_deaths", "new_deaths"]]

# Convert date
df['date'] = pd.to_datetime(df['date'])

# Save cleaned version
df.to_csv("data/owid_covid_clean.csv", index=False)
print("✅ OWID data cleaned and saved as owid_covid_clean.csv")
