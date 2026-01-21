"""
Retriever Module
Retrieves relevant documents from vector store based on query.
"""

from typing import List, Tuple
from .embeddings import EmbeddingModel
from .vectorstore import FAISSVectorStore


class DocumentRetriever:
    """Retrieves relevant documents for a given query."""
    
    def __init__(self, embedding_model: EmbeddingModel, vector_store: FAISSVectorStore):
        """
        Initialize retriever.
        
        Args:
            embedding_model: Embedding model instance
            vector_store: Vector store instance
        """
        self.embedding_model = embedding_model
        self.vector_store = vector_store
    
    def retrieve(self, query: str, k: int = 3) -> List[str]:
        """
        Retrieve top-k relevant documents for a query.
        
        Args:
            query: User question
            k: Number of documents to retrieve
            
        Returns:
            List of relevant document chunks
        """
        # Embed the query
        query_embedding = self.embedding_model.embed_query(query)
        
        # Search vector store
        results = self.vector_store.search(query_embedding, k=k)
        
        # Extract just the documents (ignore distances)
        documents = [doc for doc, _ in results]
        
        return documents
