# task4_rag_chatbot.py
# Simple Retrieval-Augmented Chatbot

from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

class RAGChatbot:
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

    def get_response(self, query, k=2):
        # Encode query
        query_embedding = self.model.encode([query])
        
        # Search in FAISS index
        distances, indices = self.index.search(np.array(query_embedding), k)
        
        # Retrieve top results
        retrieved_docs = [self.documents[idx] for idx in indices[0]]
        
        # Create simple response
        response = "Based on what I found:\n"
        for doc in retrieved_docs:
            response += f"- {doc}\n"
        
        return response


if __name__ == "__main__":
    # Example knowledge base
    documents = [
        "Artificial Intelligence is transforming industries worldwide.",
        "Machine Learning is a subset of AI that focuses on learning from data.",
        "Natural Language Processing enables computers to understand human language.",
        "Deep Learning uses neural networks with many layers to analyze complex patterns.",
        "Python is a popular programming language for AI and data science."
    ]
    
    chatbot = RAGChatbot(documents)
    
    # Example conversation
    while True:
        query = input("\nYou: ")
        if query.lower() in ["exit", "quit", "bye"]:
            print("Chatbot: Goodbye!")
            break
        
        response = chatbot.get_response(query)
        print(f"Chatbot:\n{response}")
