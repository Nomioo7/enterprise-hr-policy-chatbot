"""
Vector Store Module
Manages FAISS vector database for similarity search.
"""

import faiss
import numpy as np
import pickle
from typing import List, Tuple


class FAISSVectorStore:
    """Simple FAISS vector store for document embeddings."""
    
    def __init__(self, dimension: int = 384):
        """
        Initialize FAISS index.
        
        Args:
            dimension: Dimension of embeddings (384 for all-MiniLM-L6-v2)
        """
        self.dimension = dimension
        self.index = faiss.IndexFlatL2(dimension)
        self.documents = []
        print(f"✅ FAISS index initialized (dimension: {dimension})")
    
    def add_documents(self, documents: List[str], embeddings: List[List[float]]):
        """
        Add documents and their embeddings to the index.
        
        Args:
            documents: List of text chunks
            embeddings: List of embedding vectors
        """
        # Convert embeddings to numpy array
        embeddings_array = np.array(embeddings).astype('float32')
        
        # Add to FAISS index
        self.index.add(embeddings_array)
        
        # Store documents
        self.documents.extend(documents)
        
        print(f"✅ Added {len(documents)} documents to vector store")
    
    def search(self, query_embedding: List[float], k: int = 3) -> List[Tuple[str, float]]:
        """
        Search for similar documents.
        
        Args:
            query_embedding: Query embedding vector
            k: Number of results to return
            
        Returns:
            List of (document, distance) tuples
        """
        # Convert query to numpy array
        query_array = np.array([query_embedding]).astype('float32')
        
        # Search FAISS index
        distances, indices = self.index.search(query_array, k)
        
        # Return documents with their distances
        results = []
        for idx, distance in zip(indices[0], distances[0]):
            if idx < len(self.documents):
                results.append((self.documents[idx], float(distance)))
        
        return results
    
    def save(self, path: str = "faiss_index"):
        """Save the FAISS index and documents."""
        faiss.write_index(self.index, f"{path}.index")
        with open(f"{path}.pkl", "wb") as f:
            pickle.dump(self.documents, f)
        print(f"✅ Vector store saved to {path}")
    
    def load(self, path: str = "faiss_index"):
        """Load the FAISS index and documents."""
        self.index = faiss.read_index(f"{path}.index")
        with open(f"{path}.pkl", "rb") as f:
            self.documents = pickle.load(f)
        print(f"✅ Vector store loaded from {path}")
