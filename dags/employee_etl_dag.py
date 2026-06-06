from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG(
    dag_id="employee_etl",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False
) as dag:
    
    validate_task = BashOperator(
        task_id="validate",
        bash_command="python /opt/airflow/scripts/validate.py"
    )

    transform_task = BashOperator(
        task_id="transform",
        bash_command="python /opt/airflow/scripts/transform.py"
    )

    load_task = BashOperator(
        task_id="load",
        bash_command="python /opt/airflow/scripts/load.py"
    )

    report_task = BashOperator(
        task_id="report",
        bash_command="python /opt/airflow/scripts/report.py"
    )

    validate_task >> transform_task >> load_task >> report_task

