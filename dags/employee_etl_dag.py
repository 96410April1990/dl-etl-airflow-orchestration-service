from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG(
    dag_id="employee_etl_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False
) as dag:
    
    validate_task = BashOperator(
        task_id="validate_raw_data",
        bash_command="python3 /Users/r0n01gu/Documents/QA-Automation-Repo/dl-etl-airflow-orchestration-service/scripts/validate.py"
    )

    transform_task = BashOperator(
        task_id="transform_data",
        bash_command="python3 /Users/r0n01gu/Documents/QA-Automation-Repo/dl-etl-airflow-orchestration-service/scripts/transform.py"
    )

    load_task = BashOperator(
        task_id="load_data",
        bash_command="python3 /Users/r0n01gu/Documents/QA-Automation-Repo/dl-etl-airflow-orchestration-service/scripts/load.py"
    )

    report_task = BashOperator(
        task_id="generate_report",
        bash_command="python3 /Users/r0n01gu/Documents/QA-Automation-Repo/dl-etl-airflow-orchestration-service/scripts/report.py"
    )

    quality_task = BashOperator(
        task_id="data_quality_check",
        bash_command="python3 /Users/r0n01gu/Documents/QA-Automation-Repo/dl-etl-airflow-orchestration-service/scripts/quality_check.py"
    )

    

    validate_task >> transform_task >> load_task >> report_task >> quality_task

