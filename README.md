🧠 Social-to-Lead Agentic Workflow (FlowCRM)
Overview

This project implements a GenAI-powered conversational agent for a fictional SaaS product called FlowCRM.
The agent is designed to handle product-related queries, detect high-intent users, and capture leads through an agentic workflow.

The focus of this project is agent behavior and decision-making, not UI or cloud deployment.

🎯 Problem Statement

SaaS businesses often receive early-stage user queries via social channels (chat, landing pages, support widgets).
Most chatbots either:

Answer everything blindly, or

Ask for contact details too early.

This agent solves that by:

Understanding user intent

Using RAG for factual answers

Switching to lead qualification mode only when intent is high

Triggering tool-based actions (lead capture)

🧩 Agent Capabilities

The agent can:

Answer product & support queries using RAG

Detect pricing/demo intent

Ask follow-up questions strategically

Capture lead information via tools

Run fully locally using open-source models

🏗️ Architecture
User Input
   ↓
Intent Classifier (LLM-based)
   ↓
Agent Router (Decision Logic)
   ├── Product / Support → RAG → Answer
   ├── Pricing / Demo → Lead Qualification
   └── Low Intent → Clarification
   ↓
Tool Execution (Lead Capture)

🧠 Intent Detection

The agent classifies each user message into one of the following intents:

PRODUCT_QUERY

PRICING_INTENT

DEMO_INTENT

SUPPORT

LOW_INTENT

Intent classification is performed using a local LLM prompt, returning structured JSON output.

This avoids brittle keyword-based logic and enables more natural conversations.

📚 Retrieval-Augmented Generation (RAG)

RAG is used only for factual queries.

Knowledge Base

features.md

pricing.md

faq.md

Stack

sentence-transformers for embeddings

FAISS for vector similarity search

When a relevant query is detected, the agent retrieves the most relevant documents and injects them into the LLM prompt to produce grounded responses.

🛠️ Tool Execution

The agent can execute tools when high-intent is detected.

Example Tool

capture_lead(name, email, company, intent)

This simulates sending qualified leads to a CRM system.

The key point:
👉 The LLM decides when to trigger the tool, not hardcoded rules.

🤖 LLM & Model Choice

This project intentionally uses local, free, open-source models via Ollama.

Why?

Avoids dependency on paid APIs

Demonstrates agent design independent of vendors

Fully reproducible and offline-capable

Stack

Ollama

llama3 model

Local REST API (/api/generate)

🚀 How to Run
1. Install Ollama

https://ollama.com

ollama pull llama3

2. Create virtual environment
python -m venv venv
venv\Scripts\Activate.ps1   # Windows PowerShell

3. Install dependencies
pip install faiss-cpu sentence-transformers requests

4. Run the agent
python app.py

🧪 Example Interaction
User: How much does it cost?
Agent: I can share detailed pricing or set up a quick demo.
       If you’d like, please share your email and company name.

User: test@gmail.com
📩 LEAD CAPTURED
{'name': 'User', 'email': 'test@gmail.com', 'company': 'Unknown', 'intent': 'PRICING_INTENT'}

🔮 Future Improvements

Multi-turn memory (persist user details)

Confidence scoring for intent classification

FastAPI wrapper for deployment

CRM / webhook integrations

UI frontend

🧠 Key Takeaway

This project focuses on agentic workflow design:

Decision-making over raw generation

Business-aware conversation flow

Clean separation of concerns
