import json
from agent.llm import call_llm

def classify_intent(message):
    prompt = f"""
Classify the intent into one of:
PRODUCT_QUERY
PRICING_INTENT
DEMO_INTENT
LOW_INTENT
SUPPORT

Respond ONLY in JSON.

Message: "{message}"
"""
    response = call_llm(prompt)

    try:
        return json.loads(response)
    except:
        return {"intent": "LOW_INTENT"}
