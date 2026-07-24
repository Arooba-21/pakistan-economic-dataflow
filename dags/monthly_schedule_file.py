from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from datetime import datetime
import subprocess
import sys

dag = DAG(
    'monthly_macro_pipeline',
    start_date=datetime(2026, 1, 1),
    schedule='@monthly',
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

def extract_gdp():        run_script('gdp_raw_data.py')
def extract_inflation():  run_script('inflation_raw_data.py')
def extract_unemployment():run_script('unemployment_raw_data.py')
def extract_export():    run_script('export_data.py')
def extract_import():    run_script('import_data.py')
def extract_govt_debt():  run_script('government_debt_raw_data.py')

# Tasks
gdp_task =    PythonOperator(task_id='extract_gdp',        python_callable=extract_gdp,         dag=dag)
inf_task =    PythonOperator(task_id='extract_inflation',   python_callable=extract_inflation,    dag=dag)
unemp_task =  PythonOperator(task_id='extract_unemployment',python_callable=extract_unemployment, dag=dag)
exp_task =    PythonOperator(task_id='extract_export',     python_callable=extract_export,      dag=dag)
imp_task =    PythonOperator(task_id='extract_import',     python_callable=extract_import,      dag=dag)
debt_task =   PythonOperator(task_id='extract_govt_debt',   python_callable=extract_govt_debt,    dag=dag)

dbt_task = BashOperator(
    task_id='run_dbt_monthly',
    bash_command='''
        cd /opt/airflow/project &&
        pip install dbt-postgres -q &&
        dbt run --profiles-dir /opt/airflow/project --select stg_gdp_growth stg_inflation stg_unemployment stg_exports stg_imports stg_government_debt gdp_growth inflation_summary unemployment_rate trade_summary government_debt_summary
    ''',
    dag=dag
)
sync_task = BashOperator(
    task_id='sync_to_supabase',
    bash_command='python /opt/airflow/project/dags/daily_supa_data.py',
    dag=dag
)

# Flow - sab parallel, phir dbt, phir supabase sync
[gdp_task, inf_task, unemp_task, exp_task, imp_task, debt_task] >> dbt_task >> sync_task
