"""
Embeddings Module
Creates embeddings using sentence-transformers for semantic search.
"""

from sentence_transformers import SentenceTransformer


class EmbeddingModel:
    """Wrapper for sentence-transformers embedding model."""
    
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        """
        Initialize the embedding model.
        
        Args:
            model_name: Name of the sentence-transformers model
        """
        print(f"📥 Loading embedding model: {model_name}")
        self.model = SentenceTransformer(model_name)
        print(f"✅ Embedding model loaded successfully")
    
    def embed_documents(self, texts: list) -> list:
        """
        Embed a list of documents.
        
        Args:
            texts: List of text strings
            
        Returns:
            List of embeddings
        """
        return self.model.encode(texts, show_progress_bar=True).tolist()
    
    def embed_query(self, text: str) -> list:
        """
        Embed a single query.
        
        Args:
            text: Query string
            
        Returns:
            Query embedding
        """
        return self.model.encode([text])[0].tolist()
