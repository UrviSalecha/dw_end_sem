# @task.bash task processes that echoes " processing <data> : <interval start> to <interval end> using Jinja "
# Write the task
# for the run with logical date 3 Dec 2026 what does {{ ds }} become?
# Why does the tempelate break using f string

from airflow.sdk import task

@task.bash
def process_data():
    return 'echo "Processing data: {{ data }} : {{ data_interval_start }} to {{ data_interval_end }}"'

# breaks  Because Python f-strings interpret {} as Python expression placeholders.