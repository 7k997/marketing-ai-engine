from google import genai
from google.genai import types

class AIEngine:
    def __init__(self, project_id, location, model_name):
        self.client = genai.Client(
            vertexai = True,
            project = project_id, 
            location = location
        )
        self.model = model_name

    def analyze_sentiment(self, text):
        """Use Gemini AI to analyze the sentiment of a given text."""
        if not text or not str(text).strip():
            return "NEUTRAL"

        config = types.GenerateContentConfig(
            system_instruction="You are a marketing data analyzer. Your ONLY task is to return one of these three words: POSITIVE, NEGATIVE, or NEUTRAL.",
            temperature=0.0,
        )
            
        prompt = f"Analyze the following marketing feedback and determine the sentiment: '{text}'"

        try:
            response = self.client.models.generate_content(
                model = self.model,
                contents = prompt,
                config = config
            )
            return response.text.strip().upper()
        except Exception as e:
            print(f"Error during AI analysis: {e}")
            return "ERROR"

    def generate_creative_brief(self, top_campaigns):
        """Task: Creative Ad generation"""

        context = "\n".join([
            f"- Previous Ad: {c['feedback']} (Score: {c['score']})"
            for c in top_campaigns
        ])

        prompt = f"Based on these high-performing ads:\n{context}\n\nSuggest 3 new ad copy variations."

        config = types.GenerateContentConfig(
            system_instruction=(
                "You are a creative director. Return a JSON object with a key 'suggestions' "
                "containing a list of objects. Each object must have 'headline' and 'focus_point'."
            ),
            temperature=0.7,
            response_mime_type="application/json"
        )

        try:
            response = self.client.models.generate_content(
                model = self.model,
                contents = prompt,
                config = config
            )
            return response.text.strip()
        except Exception as e:
            print(f"Error during AI analysis: {e}")
            return "ERROR"