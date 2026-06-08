import pandas as pd
from db import engine

def generate_report():
    query = """
    SELECT *
    FROM employee_airflow_processed
    """

    with engine.connect() as conn:
        df = pd.read_sql(
            query,
            conn
        )

    df.to_csv(
        "employee_report.csv",
        index=False
    )

    print("Report Generated")

if __name__ == "__main__":
    generate_report()

