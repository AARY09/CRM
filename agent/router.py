from agent.llm import call_llm

def route(intent, message, docs, index, retrieve):
    if intent in ["PRODUCT_QUERY", "SUPPORT"]:
        context = "\n".join(retrieve(message, docs, index))
        prompt = f"""
Use the context below to answer.

Context:
{context}

Question:
{message}
"""
        return call_llm(prompt)

    if intent in ["PRICING_INTENT", "DEMO_INTENT"]:
       return (
    "I can share detailed pricing or set up a quick demo.\n"
    "If you’d like, please share your email and company name."
)

    return "Can you clarify what you're looking for?"
