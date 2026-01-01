import warnings
warnings.filterwarnings("ignore", category = UserWarning, module = "redislite")

import os
from flask import Flask, request, jsonify
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from redislite import Redis
from datetime import datetime, timezone

from ai_engine import AIEngine
from db_handler import DBHandler
from analytics import calculate_campaign_score

app = Flask(__name__)

redis_db_path = os.path.join(os.getcwd(), "redis_storage.db")
redis_instance = Redis(redis_db_path)

limiter = Limiter(
    get_remote_address,
    app = app,
    default_limits = ["100 per day", "30 per hour"],
    storage_uri = "redis://",
    storage_options = {"connection_pool": redis_instance.connection_pool}
)

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "gcp-key.json"

PROJECT_ID = "marketing-ai-dev-482900" 
DATASET_ID = "marketing_data"
TABLE_ID = "campaign_performance"
LOCATION = "us-central1"
MODEL_NAME = "gemini-2.5-flash"

FLASK_HOST = "0.0.0.0"
FLASK_PORT = 5000
FLASK_DEBUG = True

ai = AIEngine(PROJECT_ID, LOCATION, MODEL_NAME)
db = DBHandler(PROJECT_ID, DATASET_ID, TABLE_ID)


@app.route('/analyze', methods=['POST'])
@limiter.limit("5 per minute")
def analyze_endpoint():
    data = request.json
    if not data:
        return jsonify({
            "status": "error",
            "message": "No data received"
        }), 400

    if isinstance(data, dict):
        data = [data]

    results_to_save = []

    print(f"Processing {len(data)} items...")

    for item in data:
        text_to_analyze = item.get('text', '')
        spend = item.get('spend', 0.0)
        clicks = item.get('clicks', 0)
        sentiment = ai.analyze_sentiment(text_to_analyze)
        score = calculate_campaign_score(sentiment, clicks, spend)

        results_to_save.append({
            "campaign_name": item.get('campaign_name', 'Unnamed'),
            "feedback": text_to_analyze,
            "spend": spend,
            "clicks": clicks,
            "sentiment": sentiment,
            "score": score,
            "timestamp": datetime.now(timezone.utc)
        })
    
    success = db.save_data(results_to_save)
    print("Appending data to BigQuery...")

    if success:
        return jsonify({
            "status": "success",
            "processed": len(results_to_save),
            "data": results_to_save
        }), 200
    else:
        return jsonify({
            "status": "error", 
            "message": "BigQuery insert failed"
        }), 500

@app.route('/advice', methods=['GET'])
@limiter.limit("5 per minute")
def advice_enpoint():
    top_performers = db.get_top_performers(limit=3)

    if not top_performers:
        return jsonify({"suggestions": []}), 200
    
    advices = ai.generate_creative_brief(top_performers)

    return advices, 200, {'Content-Type': 'application/json'}

if __name__ == "__main__":
    app.run(host = FLASK_HOST, port = FLASK_PORT, debug = FLASK_DEBUG)