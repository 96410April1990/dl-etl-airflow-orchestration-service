import pandas as pd
from db import engine

def quality_check():
    query = """
    SELECT *
    FROM employee_airflow_processed
    """

    with engine.connect() as conn:
        df = pd.read_sql(
            query,
            conn
        )

    if df["salary"].isnull().any():
        raise Exception("Salary contains NULL values") 
    
    if len(df) == 0:
        raise Exception("No records found")
    
    print("Data quality passed")

if __name__ == "__main__":
    quality_check()

