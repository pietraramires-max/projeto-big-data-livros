from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.bash import BashOperator


default_args = {
    "owner": "pietra",
    "retries": 2,
    "retry_delay": timedelta(seconds=30),
}


with DAG(
    dag_id="pipeline_big_data_livros",
    description="Pipeline Medallion de livros Amazon",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    default_args=default_args,
    tags=["big-data", "livros", "medallion"],
) as dag:

    bronze = BashOperator(
        task_id="bronze",
        bash_command="""
        spark-submit \
        --packages org.apache.hadoop:hadoop-aws:3.3.4 \
        /opt/airflow/processing/pipeline_tasks.py bronze
        """,
    )

    silver = BashOperator(
        task_id="silver",
        bash_command="""
        spark-submit \
        --packages org.apache.hadoop:hadoop-aws:3.3.4 \
        /opt/airflow/processing/pipeline_tasks.py silver
        """,
    )

    gold = BashOperator(
        task_id="gold",
        bash_command="""
        spark-submit \
        --packages org.apache.hadoop:hadoop-aws:3.3.4 \
        /opt/airflow/processing/pipeline_tasks.py gold
        """,
    )

    bronze >> silver >> gold
