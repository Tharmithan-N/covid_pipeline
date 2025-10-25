import pandas as pd
import requests

# URLs
jh_url = "https://raw.githubusercontent.com/CSSEGISandData/COVID-19/master/csse_covid_19_data/csse_covid_19_time_series/time_series_covid19_confirmed_global.csv"
owid_url = "https://github.com/owid/covid-19-data/raw/master/public/data/owid-covid-data.csv"

def download_csv(url, filename):
    r = requests.get(url)
    r.raise_for_status()  # will stop if the request failed
    with open(f"data/{filename}", "wb") as f:
        f.write(r.content)
    print(f"✅ Saved {filename}")

# Download both datasets
download_csv(jh_url, "jh_covid.csv")
download_csv(owid_url, "owid_covid.csv")

# Optional: load into pandas to check
jh_df = pd.read_csv("data/jh_covid.csv")
owid_df = pd.read_csv("data/owid_covid.csv")

print("✅ All data downloaded and loaded!")
