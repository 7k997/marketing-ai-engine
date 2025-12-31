import pandas as pd
from google.cloud import bigquery

class DBHandler:
    def __init__(self, project_id, dataset_id, table_id, write_mode = "WRITE_APPEND"):
        self.client = bigquery.Client()
        self.table_ref = f"{project_id}.{dataset_id}.{table_id}"
        self.job_config = bigquery.LoadJobConfig(
            write_disposition = write_mode,
            autodetect = False,
        )

    def save_data(self, data_list):
        if not data_list:
            print("No data to save")
            return True

        df = pd.DataFrame(data_list)
        
        df['timestamp'] = pd.to_datetime(df['timestamp'], utc = True).dt.floor('us')
        df['spend'] = df['spend'].astype(float)
        df['clicks'] = df['clicks'].astype(int)
        df['score'] = df['score'].astype(float)
        df['feedback'] = df['feedback'].astype(str)

        column_order = ['campaign_name', 'spend', 'clicks', 'sentiment', 'score', 'timestamp', 'feedback']
        df = df[column_order]

        try:
            job = self.client.load_table_from_dataframe(
                df, self.table_ref, job_config = self.job_config)
            job.result()
            return True
        except Exception as e:
            print(f"Database Error: {e}")
            return False

    def get_top_performers(self, limit = 5):
        """Fetches the highest-scoring campaigns to use as AI context."""
        query = f"""
            SELECT feedback, campaign_name, score
            FROM `{self.table_ref}`
            WHERE score IS NOT NULL
            ORDER BY score DESC
            LIMIT {limit}
        """
        try:
            query_job = self.client.query(query)
            return [dict(row) for row in query_job]
        except Exception as e:
            print(f"Query Error: {e}")
            return []