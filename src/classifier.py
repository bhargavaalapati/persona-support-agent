# src/classifier.py
import os
import json
import time
import random
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

def classify_customer_persona(user_message: str, max_retries=3) -> dict:
    """
    Analyzes the user's message and classifies it into one of the three target personas.
    Includes Exponential Backoff to handle 503/429 API errors.
    """
    client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY", ""))

    # TIGHTENED PROMPT: We clearly define the hierarchy of importance
    system_instruction = (
        "You are an advanced classification engine. Your task is to analyze the "
        "incoming support message and classify it into EXACTLY ONE of three personas.\n\n"
        "RULES FOR CLASSIFICATION (Read Carefully):\n"
        "1. 'Technical Expert': If the message contains specific technical jargon, HTTP status codes (e.g., 401, 502), mentions APIs, webhooks, or logs, YOU MUST CLASSIFY THEM AS TECHNICAL EXPERT, even if they sound angry or urgent.\n"
        "2. 'Business Executive': If the message focuses on SLAs, ROI, financial impact, or requests 'executive summaries' and timelines.\n"
        "3. 'Frustrated User': If the message lacks advanced technical jargon/business terms but relies heavily on emotional language (e.g., 'stupid', 'broken', ALL CAPS) or general desperation.\n\n"
        "Provide your evaluation strictly in the requested JSON structure."
    )

    response_schema = {
        "type": "OBJECT",
        "properties": {
            "persona": {
                "type": "STRING",
                "enum": ["Technical Expert", "Frustrated User", "Business Executive"]
            },
            "confidence": {"type": "NUMBER"},
            "reasoning": {"type": "STRING"}
        },
        "required": ["persona", "confidence", "reasoning"]
    }

    # EXPONENTIAL BACKOFF LOGIC
    for attempt in range(max_retries):
        try:
            response = client.models.generate_content(
                model='gemini-3.5-flash',
                contents=user_message,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    response_mime_type="application/json",
                    response_schema=response_schema,
                    temperature=0.0 # Dropped to 0.0 for maximum consistency
                )
            )
            return json.loads(response.text)
            
        except Exception as e:
            print(f"[Attempt {attempt+1}/{max_retries}] Classification Error: {e}")
            if attempt == max_retries - 1:
                # If we fail all retries, return the safe fallback
                return {"persona": "Technical Expert", "confidence": 0.0, "reasoning": "Fallback due to maximum API retries."}
            
            # Wait before trying again (Exponential backoff: 2s, 4s, 8s...) + jitter
            sleep_time = (2 ** attempt) + random.uniform(0, 1)
            time.sleep(sleep_time)

# --- SPRINT 2 CLASSIFIER TEST RUNNER ---
if __name__ == "__main__":
    test_msgs = [
        "Our production API key stopped working with a 401 Unauthorized block. Check our logs immediately.",
        "I've tried resetting this stupid password five times and the link is broken! Help me NOW!",
        "The recent downtime violated our SLA. I need an executive summary of the impact and a timeline for a permanent fix."
    ]
    
    for msg in test_msgs:
        print(f"\nMessage: '{msg}'")
        result = classify_customer_persona(msg)
        print(f"Detected Persona: {result['persona']} (Reason: {result['reasoning']})")