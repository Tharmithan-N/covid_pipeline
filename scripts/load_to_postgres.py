import pandas as pd
from sqlalchemy import create_engine

# Database connection details
USER = "postgres"
PASSWORD = "postgres"
HOST = "localhost"
PORT = "5432"
DB = "covid_db"

# Connection URL for SQLAlchemy
engine = create_engine(f"postgresql://{USER}:{PASSWORD}@{HOST}:{PORT}/{DB}")

# Load cleaned CSVs
jh = pd.read_csv("data/jh_covid_clean.csv")
owid = pd.read_csv("data/owid_covid_clean.csv")

# Write to Postgres tables
jh.to_sql("johns_hopkins", engine, if_exists="replace", index=False)
owid.to_sql("our_world_in_data", engine, if_exists="replace", index=False)

print("✅ Data loaded into PostgreSQL successfully!")
