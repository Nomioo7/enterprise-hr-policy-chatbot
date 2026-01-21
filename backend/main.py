"""
Main Backend Module
Orchestrates the entire RAG pipeline for HR Policy Chatbot.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

from rag.loader import load_pdf
from rag.splitter import split_documents
from rag.embeddings import EmbeddingModel
from rag.vectorstore import FAISSVectorStore
from rag.retriever import DocumentRetriever
from rag.chain import RAGChain


class HRPolicyChatbot:
    """Main chatbot class that connects all RAG components."""
    
    def __init__(self):
        """Initialize the chatbot with all components."""
        print("🚀 Initializing NovaTech Industries HR Policy Chatbot...")
        
        # Load environment variables
        load_dotenv()
        self.groq_api_key = os.getenv("GROQ_API_KEY")
        
        if not self.groq_api_key:
            raise ValueError("❌ GROQ_API_KEY not found in .env file!")
        
        # Initialize components
        self.embedding_model = None
        self.vector_store = None
        self.retriever = None
        self.rag_chain = None
        
        # Setup paths
        self.project_root = Path(__file__).parent.parent
        self.data_dir = self.project_root / "data"
        self.vector_store_path = self.project_root / "faiss_index"
        
        # Initialize RAG pipeline
        self._setup_rag_pipeline()
    
    def _setup_rag_pipeline(self):
        """Set up the complete RAG pipeline."""
        
        # Check if vector store already exists
        if (Path(str(self.vector_store_path) + ".index").exists() and 
            Path(str(self.vector_store_path) + ".pkl").exists()):
            print("📂 Loading existing vector store...")
            self._load_existing_vectorstore()
        else:
            print("📚 Creating new vector store from PDF...")
            self._create_new_vectorstore()
        
        # Initialize RAG chain
        self.rag_chain = RAGChain(self.groq_api_key)
        
        print("✅ HR Policy Chatbot is ready!")
    
    def _create_new_vectorstore(self):
        """Create vector store from PDF."""
        
        # Find PDF file
        pdf_path = self.data_dir / "hr_policy.pdf"
        
        if not pdf_path.exists():
            raise FileNotFoundError(
                f"❌ HR Policy PDF not found at {pdf_path}\n"
                f"Please add your HR policy PDF to the data/ folder."
            )
        
        # Step 1: Load PDF
        pages = load_pdf(str(pdf_path))
        
        # Step 2: Split into chunks
        chunks = split_documents(pages)
        
        # Step 3: Initialize embedding model
        self.embedding_model = EmbeddingModel()
        
        # Step 4: Create embeddings
        print("🔄 Creating embeddings for documents...")
        embeddings = self.embedding_model.embed_documents(chunks)
        
        # Step 5: Create and populate vector store
        self.vector_store = FAISSVectorStore(dimension=384)
        self.vector_store.add_documents(chunks, embeddings)
        
        # Step 6: Save vector store
        self.vector_store.save(str(self.vector_store_path))
        
        # Step 7: Initialize retriever
        self.retriever = DocumentRetriever(self.embedding_model, self.vector_store)
    
    def _load_existing_vectorstore(self):
        """Load existing vector store."""
        
        # Initialize embedding model
        self.embedding_model = EmbeddingModel()
        
        # Load vector store
        self.vector_store = FAISSVectorStore(dimension=384)
        self.vector_store.load(str(self.vector_store_path))
        
        # Initialize retriever
        self.retriever = DocumentRetriever(self.embedding_model, self.vector_store)
    
    def answer_hr_query(self, question: str) -> str:
        """
        Answer HR policy questions.
        
        Args:
            question: User's question
            
        Returns:
            Answer from the chatbot
        """
        if not question or not question.strip():
            return "Please ask a question about NovaTech Industries HR policies."
        
        try:
            # Step 1: Retrieve relevant documents
            relevant_docs = self.retriever.retrieve(question, k=3)
            
            # Step 2: Generate answer using RAG chain
            answer = self.rag_chain.generate_answer(question, relevant_docs)
            
            return answer
            
        except Exception as e:
            print(f"❌ Error answering query: {str(e)}")
            return "Sorry, I encountered an error processing your question. Please try again."


# Global chatbot instance (initialized once)
_chatbot_instance = None


def get_chatbot():
    """Get or create the chatbot instance."""
    global _chatbot_instance
    
    if _chatbot_instance is None:
        _chatbot_instance = HRPolicyChatbot()
    
    return _chatbot_instance


def answer_hr_query(question: str) -> str:
    """
    Main entry point for answering HR queries.
    This function is called by the Streamlit frontend.
    
    Args:
        question: User's question
        
    Returns:
        Answer from the chatbot
    """
    chatbot = get_chatbot()
    return chatbot.answer_hr_query(question)


# For testing purposes
if __name__ == "__main__":
    print("Testing HR Policy Chatbot...")
    
    # Initialize chatbot
    chatbot = get_chatbot()
    
    # Test questions
    test_questions = [
        "What is the leave policy?",
        "How many casual leaves are allowed?",
        "What is the weather today?"  # Non-HR question
    ]
    
    for q in test_questions:
        print(f"\n❓ Question: {q}")
        answer = answer_hr_query(q)
        print(f"💬 Answer: {answer}")
        print("-" * 80)
