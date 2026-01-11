from agent.rag import build_index, retrieve
from agent.intent_classifier import classify_intent
from agent.router import route
from agent.tools import capture_lead

docs, index = build_index()

print("🤖 FlowCRM Agent (Local & Free)")
print("Type 'exit' to quit")

while True:
    msg = input("\nUser: ")
    if msg.lower() == "exit":
        break

    intent = classify_intent(msg)["intent"]
    reply = route(intent, msg, docs, index, retrieve)
    print("Agent:", reply)

    if intent in ["PRICING_INTENT", "DEMO_INTENT"] and "@" in msg:
        capture_lead("User", msg, "Unknown", intent)
