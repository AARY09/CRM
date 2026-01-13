User Message
     |
     v
+---------------------+
| Intent Classification|
+---------------------+
     |
     v
+---------------------+
|   Agent Router      |
+---------------------+
     |
     |-------------------------------|
     |                               |
     v                               v
+---------------------+     +-------------------------+
| Product / Support   |     | Pricing / Demo Intent   |
| Query Detected      |     | (High Intent)           |
+---------------------+     +-------------------------+
     |                               |
     v                               v
+---------------------+     +-------------------------+
| RAG Retrieval       |     | Lead Qualification      |
| (KB Documents)      |     | Ask for Email / Demo    |
+---------------------+     +-------------------------+
     |                               |
     v                               v
+---------------------+     +-------------------------+
| LLM Answer          |     | Tool Execution          |
| (Grounded Response) |     | Capture Lead            |
+---------------------+     +-------------------------+