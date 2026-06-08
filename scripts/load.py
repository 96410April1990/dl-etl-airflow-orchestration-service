import os
import pandas as pd
from db import engine

REPORTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "reports")
os.makedirs(REPORTS_DIR, exist_ok=True)

def load():
    df = pd.read_csv(
        os.path.join(REPORTS_DIR, "employee_transformed.csv")
    )

    with engine.begin() as conn:
        df.to_sql(
            "employee_airflow_processed",
            conn,
            if_exists="replace",
            index=False
        )

    print(
        f"{len(df)} records loaded into the employee_airflow_processed table"
    )

if __name__ == "__main__":
    load()



