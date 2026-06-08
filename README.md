# DL ETL Airflow Orchestration Service

An Apache Airflow project that orchestrates the employee ETL pipeline — extracting records from Kafka, applying transformation rules, and loading the results into PostgreSQL.

## Overview

This service schedules and monitors the employee data pipeline using Airflow DAGs. It is designed to complement the `dl-etl-data-transformation-service` by providing a managed, observable orchestration layer.

## Project Structure

```
.
├── dags/
│   └── employee_etl_dag.py   # Main ETL pipeline DAG
├── plugins/
│   └── __init__.py           # Airflow plugins package
├── config/
│   └── config.py             # Centralised configuration (reads from env vars)
├── tests/
│   └── test_employee_etl_dag.py  # Unit tests for DAG and transform logic
├── logs/                     # Airflow task logs (git-ignored)
├── .env.example              # Environment variable template
└── requirements.txt          # Python dependencies
```

## DAG: `employee_etl_pipeline`

| Property          | Value                |
|-------------------|----------------------|
| Schedule          | `@hourly`            |
| Catchup           | Disabled             |
| Retries           | 2 (5-minute delay)   |
| Tags              | etl, employee, kafka, postgresql |

### Task Flow

```
start → extract_from_kafka → transform_records → load_to_database → end
```

| Task                 | Description                                              |
|----------------------|----------------------------------------------------------|
| `extract_from_kafka` | Polls `employee-topic` and pushes raw records to XCom   |
| `transform_records`  | Applies salary uplift (10%) and computes bonus           |
| `load_to_database`   | Inserts transformed records into `employee_processed`    |

## Prerequisites

- Python 3.9+
- Apache Airflow 2.9+
- Apache Kafka (with `employee-topic` created)
- PostgreSQL with an `employee_db` database

### PostgreSQL Table

```sql
CREATE TABLE employee_processed (
    emp_id         TEXT,
    name           TEXT,
    salary         NUMERIC,
    bonus          NUMERIC,
    department     TEXT,
    processed_time TIMESTAMP
);
```

## Setup

1. **Create and activate a virtual environment:**

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables** — copy `.env.example` to `.env` and fill in your values:

   ```bash
   cp .env.example .env
   ```

4. **Point Airflow at the project DAGs folder:**

   ```bash
   export AIRFLOW_HOME=$(pwd)
   export AIRFLOW__CORE__DAGS_FOLDER=$(pwd)/dags
   ```

5. **Initialise the Airflow metadata database:**

   ```bash
   airflow db init
   ```

6. **Create an admin user:**

   ```bash
   airflow users create \
     --username admin \
     --password admin \
     --firstname Admin \
     --lastname User \
     --role Admin \
     --email admin@example.com
   ```

## Running Airflow

Start the scheduler and web server in separate terminals:

```bash
# Terminal 1 — scheduler
airflow scheduler

# Terminal 2 — web server
airflow webserver --port 8080
```

Open the Airflow UI at [http://localhost:8080](http://localhost:8080), then enable and trigger the `employee_etl_pipeline` DAG.

## Running Tests

```bash
python3 -m pytest tests/ -v
```

## Dependencies

| Package              | Purpose                        |
|----------------------|--------------------------------|
| `apache-airflow`     | Workflow orchestration         |
| `kafka-python`       | Kafka consumer client          |
| `sqlalchemy`         | Database ORM / connection pool |
| `psycopg2-binary`    | PostgreSQL driver              |



# Create virtual environment

python3 -m venv airflow-venv

# Activate virtual environment

source airflow-venv/bin/activate

# Install airflow

export AIRFLOW_VERSION=2.10.0
export PYTHON_VERSION=3.11

pip3 install \
"apache-airflow==${AIRFLOW_VERSION}" \
--constraint \
"https://raw.githubusercontent.com/apache/airflow/constraints-${AIRFLOW_VERSION}/constraints-${PYTHON_VERSION}.txt"

# To check the airflow version

airflow version

# Initialize airflow - Choose a home directory

export AIRFLOW_HOME=~/airflow

airflow db migrate

# Create Admin User

airflow users create \
--username admin \
--firstname Rohith \
--lastname Nandakumar \
--role Admin \
--email rohithkumar1990@gmail.com \
--password admin

mkdir dags

cd dags

Place your 'employee_etl_dag.py' file in this directory - /Users/r0n01gu/airflow/dags

# Start Scheduler

# Terminal 1
airflow scheduler

# Terminal 2
airflow webserver --port 8081

Open http://localhost:8081 -> username: admin -> password: admin

Find the dag using the dag ID -> example: employee_etl_pipeline -> Enable it and trigger the DAG






