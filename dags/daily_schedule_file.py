from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from datetime import datetime
import subprocess
import sys

dag = DAG(
    'daily_market_pipeline',
    start_date=datetime(2026, 1, 1),
    schedule='@daily',
    catchup=False
)

def run_script(script_name):
    result = subprocess.run(
        [sys.executable, f'/opt/airflow/project/scripts/{script_name}'],
        capture_output=True, text=True
    )
    print(result.stdout)
    if result.returncode != 0:
        raise Exception(result.stderr)

def extract_exchange():
    run_script('load_raw_data.py')

def extract_gold():
    run_script('gold_rate_raw_data.py')

def extract_petrol():
    run_script('petrol_prices_scrapping.py')

# Tasks
exchange_task = PythonOperator(task_id='extract_exchange', python_callable=extract_exchange, dag=dag)
gold_task = PythonOperator(task_id='extract_gold', python_callable=extract_gold, dag=dag)
petrol_task = PythonOperator(task_id='extract_petrol', python_callable=extract_petrol, dag=dag)

dbt_task = BashOperator(
    task_id='run_dbt_daily',
    bash_command='''
        cd /opt/airflow/project &&
        pip install dbt-postgres -q &&
        dbt run --profiles-dir /opt/airflow/project --select stg_exchange_rates stg_gold_prices stg_fuel_prices exchange_summary gold_pkr_summary fuel_analysis
    ''',
    dag=dag
)
sync_task = BashOperator(
    task_id='sync_to_supabase',
    bash_command='python /opt/airflow/project/dags/daily_supa_data.py',
    dag=dag
)
# Flow - exchange, gold, petrol parallel chalein, phir dbt,phir supa
[exchange_task, gold_task, petrol_task] >> dbt_task>>sync_task
