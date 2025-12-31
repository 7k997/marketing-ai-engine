import os
import pandas as pd
from google.cloud import bigquery, aiplatform
from datetime import datetime, timezone
from vertexai.generative_models import GenerativeModel

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "gcp-key.json"

PROJECT_ID = "marketing-ai-dev-482900" 
DATASET_ID = "marketing_data"
TABLE_ID = "campaign_performance"
LOCATION = "us-central1"

MODEL_NAME = "gemini-2.5-flash"

aiplatform.init(project=PROJECT_ID, location=LOCATION)
model = GenerativeModel(MODEL_NAME)

def analyze_sentiment(text):
    """Use Gemini AI to analyze the sentiment of a given text."""
    prompt = f"Analyze the sentiment of this marketing feedback: '{text}'. Return only one word: POSITIVE, NEGATIVE, or NEUTRAL."
    try:
        response = model.generate_content(prompt)
        return response.text.strip().upper()
    except Exception as e:
        print(f"Error during AI analysis: {e}")
        return "ERROR"

def main():
    #Hardcoded testing feedback case
    test_feedback = "The new ad campaign is incredibly creative and effective!"

    print(f"Analyzing sentiment for: '{test_feedback}'")
    sentiment = analyze_sentiment(test_feedback)
    print(f"AI Result: {sentiment}")

    data = [{
        "campaign_name": "AI sentiment pilot",
        "spend": 150.0,
        "clicks": 420,
        "sentiment": sentiment,
        "score": 0.95,
        "timestamp": datetime.now(timezone.utc)
    }]

    df = pd.DataFrame(data)
    df['timestamp'] = pd.to_datetime(df['timestamp'])

    client = bigquery.Client()
    
    table_ref = f"{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}"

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
    main()