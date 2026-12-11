from datetime import datetime
from airflow.sdk import DAG,task

with DAG(
    dag_id="testsec_dag",
    start_date=datetime(2026, 12, 1),
    schedule=None,
    catchup=False,
) as dag:

    @task
    def start():
        print("Workflow started!")

    @task
    def process_data():
        print("Processing data testing...")

    @task
    def finish():
        print("Workflow completed!")

    task1 = start()
    task2 = process_data()
    task3 = finish()

    task1 >> task2 >> task3