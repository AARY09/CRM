from agent.rag import build_index, retrieve
from agent.intent_classifier import classify_intent
from agent.router import route
from agent.tools import capture_lead

docs, index = build_index()

print("🤖 FlowCRM Agent (Stateful & Local)")
print("Type 'exit' to quit")

awaiting_lead = False
pending_intent = None

while True:
    user_input = input("\nUser: ")
    if user_input.lower() == "exit":
        break

    # 🔒 LEAD-CAPTURE MODE (NO RECLASSIFICATION)
    if awaiting_lead:
        if "@" in user_input:
            parts = user_input.split()
            email = next(p for p in parts if "@" in p)
            company = user_input.replace(email, "").strip() or "Unknown"

            capture_lead(
                name="User",
                email=email,
                company=company,
                intent=pending_intent
            )

            # ✅ AFTER LEAD → RETURN PRICING
            pricing = retrieve("pricing", docs, index)
            print("\nAgent: Thanks! Here are our pricing plans:\n")
            print("\n".join(pricing))

            awaiting_lead = False
            pending_intent = None
        else:
            print("Agent: Please share a valid email to proceed.")
        continue

    # 🧠 NORMAL FLOW
    intent = classify_intent(user_input)["intent"]
    response = route(intent, user_input, docs, index, retrieve)
    print("Agent:", response)

    if intent in ["PRICING_INTENT", "DEMO_INTENT"]:
        awaiting_lead = True
        pending_intent = intent
