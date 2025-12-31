import os
import pandas as pd
from google.cloud import bigquery
from datetime import datetime, timezone

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "gcp-key.json"

PROJECT_ID = "marketing-ai-dev-482900" 
DATASET_ID = "marketing_data"
TABLE_ID = "campaign_performance"

def test_bigquery_upload():
    client = bigquery.Client()
    table_ref = f"{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}"

    
    test_data = [{
        "campaign_name": "Test campaign VS Code",
        "spend": 99.99,
        "clicks": 50,
        "sentiment": "POSITIVE",
        "score": 0.9,
        "timestamp": datetime.now(timezone.utc)
    }]

    df = pd.DataFrame(test_data)

    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    job_config = bigquery.LoadJobConfig(
        write_disposition="WRITE_APPEND",
    )

    print("Appending data to BigQuery...")
    try:
        job = client.load_table_from_dataframe(df, table_ref, job_config=job_config)
        job.result()
        print(f"Success! Data in table {TABLE_ID}.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_bigquery_upload()