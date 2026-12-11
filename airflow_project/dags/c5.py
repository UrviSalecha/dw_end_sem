
from datetime import datetime
import pendulum

from airflow.sdk import DAG, task
from airflow.timetables.interval import CronDataIntervalTimetable
from airflow.providers.standard.operators.bash import BashOperator


with DAG(
    dag_id="rides_incremental_load",
    schedule=CronDataIntervalTimetable(
        "@daily",
        timezone="Asia/Kolkata"
    ),
    start_date=pendulum.datetime(2026, 12, 1, tz="Asia/Kolkata"),
    end_date=pendulum.datetime(2026, 12, 4, 23, 59, tz="Asia/Kolkata"),
    catchup=True
) as dag:

    # 1. Extract
    @task
    def extract(**context):
        start = context["data_interval_start"]
        end = context["data_interval_end"]

        print("SQL to execute:")
        print(f"""
            SELECT *
            FROM rides
            WHERE ride_date >= '{start.date()}'
            AND ride_date < '{end.date()}';
        """)

        return {
            "rows": 12,
            "day": start.date().isoformat()
        }

    # 2. Transform
    @task
    def transform(data):
        rows = data["rows"]
        return rows - 5

    # 3. Load
    @task.bash
    def load(rows):
        return f'echo "Loaded {rows} rows for {{ ds }}"'

    # 4. Archive (classic BashOperator)
    archive = BashOperator(
        task_id="archive",
        bash_command='echo "Archiving rides data for {{ ds }}"'
    )

    extracted = extract()
    transformed = transform(extracted)
    loaded = load(transformed)

    loaded >> archive

#4DAG runs 
# Answers to the questions
# 1. How many runs are created?

# 4 runs.
# - 1 December 2026
# - 2 December 2026
# - 3 December 2026
# - 4 December 2026
# 2. What is the data interval of the first run?
# - Start: 1 December 2026, 00:00 IST
# - End: 2 December 2026, 00:00 IST
# The interval is from 1 December to 2 December.

# 3. When does the first run actually start?

# After its data interval ends, approximately 2 December 2026 at 00:00 IST, when the scheduler picks it up.

# The logical date is 1 December, but the run executes after the interval is complete.

# 4. Where are XCom values stored?

# In Airflow's metadata database by default.
# - extract() returns {"rows": 12, "day": "2026-12-01"}.
# - This dictionary is stored in XCom.
# - transform() receives it through XCom.
# - transform() returns 7.
# - load() receives 7 through XCom.
# 5. What does {{ ds }} become for the first run?

# 2026-12-01

# Important exam points:
# - @task creates a Python task.
# - @task.bash creates a Bash task.
# - BashOperator is a classic operator.
# - >> establishes task dependency.