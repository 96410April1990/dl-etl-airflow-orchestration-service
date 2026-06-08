import os
import pandas as pd
from db import engine

REPORTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "reports")
os.makedirs(REPORTS_DIR, exist_ok=True)

def transform():

    query = """
    SELECT *
    FROM employee_raw
    """

    with engine.connect() as conn:
        df = pd.read_sql(
            query,
            conn
        )

    df["name"] = (
        df["name"].str.upper()
    )

    df["salary"] = (
        df["salary"] * 1.10
    )

    df["bonus"] = (
        df["salary"] * 0.10
    )

    df.to_csv(
        os.path.join(REPORTS_DIR, "employee_transformed.csv"),
        index=False
    )

    print(
        "Transformation Complete"
    )

if __name__ == "__main__":
    transform()