import json
from agent.llm import call_llm

def classify_intent(message):
    prompt = f"""
Classify the intent into one of:
PRODUCT_QUERY
PRICING_INTENT
DEMO_INTENT
SUPPORT
LOW_INTENT

Return ONLY JSON like:
{{ "intent": "PRICING_INTENT" }}

Message:
"{message}"
"""
    try:
        return json.loads(call_llm(prompt))
    except:
        return {"intent": "LOW_INTENT"}
