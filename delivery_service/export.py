import time
import pandas as pd

from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError


DB_URL = "postgresql://postgres:postgres@postgres:5432/trips_db"


# ---------------------------------------------------------
# Wait for PostgreSQL
# ---------------------------------------------------------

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



# ---------------------------------------------------------
# Wait for monthly_summary table
# ---------------------------------------------------------

for i in range(20):

    try:

        df = pd.read_sql(

            "SELECT * FROM monthly_summary",

            engine

        )


        if len(df) > 0:

            print("monthly_summary found")

            break

        else:

            print("Table exists but empty")


    except Exception as e:

        print("monthly_summary not created yet")



    time.sleep(3)



print("Exporting aggregated results...")


print(df.head())


df.to_csv(

    "/app/data/aggregated/monthly_summary.csv",

    index=False

)


print("Export finished")