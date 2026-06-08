import pandas as pd
from db import engine

def validate():
    query = """
    SELECT * 
    FROM employee_raw
    """

    with engine.connect() as conn:
        df = pd.read_sql(
            query,
            conn
        )

    if df.empty:
        raise Exception(
            "No data found in employee_raw"
        )
    
    print(
        f"{len(df)} records validated"
    )

if __name__ == "__main__":
    validate()

