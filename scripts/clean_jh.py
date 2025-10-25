import pandas as pd

# Load the CSV
df = pd.read_csv("data/jh_covid.csv")

# Melt to make it tidy: one row per country per date
df = df.melt(
    id_vars=["Province/State", "Country/Region", "Lat", "Long"],
    var_name="Date",
    value_name="Confirmed"
)

# Convert Date to proper datetime
df['Date'] = pd.to_datetime(df['Date'])

# Save cleaned version
df.to_csv("data/jh_covid_clean.csv", index=False)
print("✅ Johns Hopkins data cleaned and saved as jh_covid_clean.csv")
