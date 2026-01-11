import faiss
import os
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def load_docs():
    docs = []
    for file in os.listdir("knowledge_base"):
        with open(f"knowledge_base/{file}", "r", encoding="utf-8") as f:
            docs.append(f.read())
    return docs

def build_index():
    docs = load_docs()
    embeddings = model.encode(docs)

    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(embeddings)

    return docs, index

def retrieve(query, docs, index, k=2):
    q_emb = model.encode([query])
    _, ids = index.search(q_emb, k)
    return [docs[i] for i in ids[0]]
