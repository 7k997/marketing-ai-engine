from google import genai
from google.genai import types

class AIEngine:
    def __init__(self, project_id, location, model_name):
        self.client = genai.Client(
            vertexai = True,
            project = project_id, 
            location = location)
        self.model = model_name
        self.config = types.GenerateContentConfig(
            system_instruction="You are a marketing data analyzer. Your ONLY task is to return one of these three words: POSITIVE, NEGATIVE, or NEUTRAL.",
            temperature=0.0,
        )

    def analyze_sentiment(self, text):
        """Use Gemini AI to analyze the sentiment of a given text."""
        if not text or not str(text).strip():
            return "NEUTRAL"
            
        prompt = f"Analyze the following marketing feedback and determine the sentiment: '{text}'"

        try:
            response = self.client.models.generate_content(
                model = self.model,
                contents = prompt,
                config = self.config
            )
            return response.text.strip().upper()
        except Exception as e:
            print(f"Error during AI analysis: {e}")
            return "ERROR"