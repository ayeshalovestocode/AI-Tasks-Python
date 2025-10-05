# task5_agent.py
# Simple AI Agent with Wikipedia lookup

from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import wikipedia

class SimpleAgent:
    def __init__(self, documents):
        # Load embedding model
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        
        # Store documents
        self.documents = documents
        
        # Encode documents
        self.doc_embeddings = self.model.encode(documents)
        
        # Setup FAISS index
        dimension = self.doc_embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(np.array(self.doc_embeddings))

    def local_search(self, query, k=1):
        """Search knowledge base for relevant documents"""
        query_embedding = self.model.encode([query])
        distances, indices = self.index.search(np.array(query_embedding), k)
        return [self.documents[idx] for idx in indices[0]]

    def wikipedia_search(self, query):
        """Search Wikipedia for additional info"""
        try:
            summary = wikipedia.summary(query, sentences=2)
            return summary
        except Exception:
            return "Sorry, I couldn’t find anything on Wikipedia."

    def answer(self, query):
        """Decide how to answer a query"""
        # Try local knowledge first
        local_results = self.local_search(query, k=1)
        
        # If local knowledge is relevant enough, use it
        if local_results:
            return f"From my knowledge: {local_results[0]}"
        
        # Otherwise, search Wikipedia
        return f"From Wikipedia: {self.wikipedia_search(query)}"


if __name__ == "__main__":
    # Example knowledge base
    documents = [
        "Artificial Intelligence is transforming industries worldwide.",
        "Machine Learning is a subset of AI that focuses on learning from data.",
        "Natural Language Processing enables computers to understand human language.",
        "Deep Learning uses neural networks with many layers to analyze complex patterns.",
        "Python is a popular programming language for AI and data science."
    ]

    agent = SimpleAgent(documents)

    # Conversation loop
    while True:
        query = input("\nYou: ")
        if query.lower() in ["exit", "quit", "bye"]:
            print("Agent: Goodbye!")
            break
        
        response = agent.answer(query)
        print(f"Agent: {response}")
