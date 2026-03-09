
from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

dag = DAG(
 'fraud_training_pipeline',
 start_date=datetime(2024,1,1),
 schedule_interval='@daily'
)

train = BashOperator(
 task_id='train_model',
 bash_command='python training/train.py',
 dag=dag
)
