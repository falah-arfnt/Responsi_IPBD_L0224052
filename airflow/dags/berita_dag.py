from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime
import requests
import sqlite3

def fetch_data():
    url = "http://host.docker.internal:8000/Berita"
    response = requests.get(url)
    return response.json()

def save_to_db(ti):
    data = ti.xcom_pull(task_ids='fetch_data_task')

    conn = sqlite3.connect('scrp_berita.db')
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS scrp_berita (
        title TEXT,
        url TEXT,
        description TEXT,
        author TEXT,
        scraped_at TEXT
    )
    """)

    for item in data['Berita']:
        cursor.execute("""
        INSERT INTO scrp_berita VALUES (?, ?, ?, ?, ?)
        """, (
            item['title'],
            item['url'],
            item['description'],
            item['author'],
            item['scraped_at']
        ))

    conn.commit()
    conn.close()

with DAG(
    dag_id='scrp_berita_pipeline',
    start_date=datetime(2026, 4, 22),
    schedule=None,   
    catchup=False
) as dag:

    fetch_data_task = PythonOperator(
        task_id='fetch_data_task',
        python_callable=fetch_data
    )

    save_to_db_task = PythonOperator(
        task_id='save_to_db_task',
        python_callable=save_to_db
    )

    fetch_data_task >> save_to_db_task