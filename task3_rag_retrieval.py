# task3_rag_retrieval.py
# Retrieval using Sentence Transformers + FAISS

from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

def run_rag_retrieval():
    # Step 1: Load embedding model
    model = SentenceTransformer("all-MiniLM-L6-v2")

    # Step 2: Create a small knowledge base (documents)
    documents = [
        "Artificial Intelligence is transforming industries worldwide.",
        "Machine Learning is a subset of AI that focuses on learning from data.",
        "Natural Language Processing enables computers to understand human language.",
        "Deep Learning uses neural networks with many layers to analyze complex patterns.",
        "Python is a popular programming language for AI and data science."
    ]

    # Step 3: Encode documents into vectors
    doc_embeddings = model.encode(documents)

    # Step 4: Initialize FAISS index
    dimension = doc_embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(doc_embeddings))

    # Step 5: Example query
    query = "What is machine learning?"
    query_embedding = model.encode([query])

    # Step 6: Search in FAISS index (top 2 results)
    k = 2
    distances, indices = index.search(np.array(query_embedding), k)

    print(f"Query: {query}\n")
    print("Top Retrieved Documents:")
    for idx in indices[0]:
        print(f"- {documents[idx]}")

if __name__ == "__main__":
    run_rag_retrieval()
