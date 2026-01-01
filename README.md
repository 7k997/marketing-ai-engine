# Data-Driven Marketing AI Insight Engine

An end-to-end AI engineering pipeline that transforms raw marketing performance data from Google BigQuery into actionable ad creative using the Gemini 2.0 LLM. The system features a local Flask backend exposed via a secure tunnel to a cloud-based ReTool dashboard.

## 🚀 The Architecture
- **Data Warehouse:** Google BigQuery stores campaign performance metrics and customer feedback.
- **Backend:** Python (Flask) handles data orchestration and prompt engineering.
- **Enterprise AI Engine:** Google Vertex AI (Gemini 2.5-Flash) analyzes sentiment and generates structured JSON ad suggestions.
- **Frontend:** ReTool Cloud provides a professional UI for marketing teams to view insights.
- **Tunneling:** ngrok provides a secure, encrypted bridge between the cloud frontend and the local OS environment.

## 🛠️ Tech Stack
- **Languages:** Python 3.x
- **Libraries:** Flask, Google-Cloud-BigQuery, Flask-Limiter, Google-GenerativeAI
- **Tools:** ReTool, ngrok, Gitw

## 📸 Dashboard Preview
![Dashboard Screenshot](images/image.png)

## 🔒 Security & Performance
- **Persistent Rate Limiting:** Implemented `Flask-Limiter` with `RedisLite` backend. To prevent API abuse and control GCP costs, strike counts are persisted to a local `redis_storage.db` file.
- **Cost Control:** Strict limits applied to AI-heavy endpoints (`/advice` and `/analyze`) to prevent unauthorized Google Cloud usage and API credit exhaustion.
- **Asynchronous UX:** Implemented a manual trigger-button flow to prevent redundant LLM calls; utilized ReTool's `isFetching` states to provide visual "Loading" feedback during the 3-5s inference window.
- **Environment Safety:** Utilizes `.gitignore` and environment variables to protect GCP service account keys.

## ⚙️ Setup Instructions

### 1. Prerequisites
- Python 3.10+
- A Google Cloud Project with BigQuery and Gemini API enabled.
- ngrok installed and authenticated.

### 2. Installation
```bash
1. **Clone the repository:**
git clone [https://github.com/7k997/marketing-ai-engine.git](https://github.com/7k997/marketing-ai-engine.git)
cd marketing-ai-engine

2. **Install dependencies:**
# It is recommended to use a virtual environment
pip install -r requirements.txt
```

### 3. Running the project

## 1. Start the backend (development):
```bash
python main.py
```

## 2. Open the tunnel:
```bash
ngrok http 5000
```

## 3. Update ReTool:
    - Copy the ngrok forwarding URL into your ReTool Resource Base URL
