from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator
with DAG("portfolio_pipeline", start_date=datetime(2026,1,1), schedule="@daily", catchup=False, tags=["portfolio"]) as dag:
    generate=BashOperator(task_id="generate_data", bash_command="python /opt/airflow/src/generate_synthetic_data.py")
    validate=BashOperator(task_id="validate", bash_command="python -m pytest /opt/airflow/tests")
    generate >> validate
