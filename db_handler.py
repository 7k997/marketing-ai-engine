import pandas as pd
from google.cloud import bigquery

class DBHandler:
    def __init__(self, project_id, dataset_id, table_id, write_mode = "WRITE_APPEND"):
        self.client = bigquery.Client()
        self.table_ref = f"{project_id}.{dataset_id}.{table_id}"
        self.job_config = bigquery.LoadJobConfig(
            write_disposition = write_mode,
        )

    def save_data(self, data_list):
        if not data_list:
            print("No data to save")
            return True

        df = pd.DataFrame(data_list)
        
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df['spend'] = df['spend'].astype(float)
        df['clicks'] = df['clicks'].astype(int)

        try:
            job = self.client.load_table_from_dataframe(
                df, self.table_ref, job_config = self.job_config)
            job.result()
            return True
        except Exception as e:
            print(f"Database Error: {e}")
            return False