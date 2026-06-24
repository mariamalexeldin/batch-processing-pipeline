import time
import pandas as pd

from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError


DB_URL = "postgresql://postgres:postgres@postgres:5432/trips_db"


for i in range(10):
    try:
        engine = create_engine(DB_URL)

        connection = engine.connect()
        connection.close()

        print("Connected to PostgreSQL")
        break

    except OperationalError:
        print("Waiting for PostgreSQL...")
        time.sleep(5)


print("Reading cleaned dataset")

df = pd.read_csv("/app/data/processed/cleaned_trips.csv")


print("Creating monthly summary")

summary = (
    df.groupby("month")
      .size()
      .reset_index(name="trip_count")
)

print(summary.head())


summary.to_sql(
    "monthly_summary",
    engine,
    if_exists="replace",
    index=False
)

print("Saved to PostgreSQL")


summary.to_csv(
    "/app/data/aggregated/summary.csv",
    index=False
)

print("summary.csv generated")

print("Aggregation completed")