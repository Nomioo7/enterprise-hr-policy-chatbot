"""
RAG Chain Module
Combines retrieval and LLM generation for question answering.
"""

from groq import Groq
from typing import List


class RAGChain:
    """RAG chain that retrieves context and generates answers using Groq LLM."""
    
    def __init__(self, groq_api_key: str, model_name: str = "llama-3.3-70b-versatile"):
        """
        Initialize RAG chain with Groq client.
        
        Args:
            groq_api_key: Groq API key
            model_name: LLM model name
        """
        self.client = Groq(api_key=groq_api_key)
        self.model_name = model_name
        print(f"✅ Groq client initialized with model: {model_name}")
    
    def generate_answer(self, query: str, context_docs: List[str]) -> str:
        """
        Generate answer using retrieved context.
        
        Args:
            query: User question
            context_docs: List of relevant document chunks
            
        Returns:
            Generated answer
        """
        # Check if we have relevant context
        if not context_docs or all(not doc.strip() for doc in context_docs):
            return "Sorry, I can only answer questions related to NovaTech Industries HR policies."
        
        # Combine context documents
        context = "\n\n".join(context_docs)
        
        # Create the prompt
        system_prompt = """You are an HR Policy Assistant for NovaTech Industries Pvt Ltd.

Your responsibilities:
1. Answer ONLY questions related to HR policies, company rules, leaves, salary, attendance, benefits, and workplace guidelines.
2. Base your answers STRICTLY on the provided context from the HR policy document.
3. If the question is NOT related to HR or company policies, respond with: "Sorry, I can only answer questions related to NovaTech Industries HR policies."
4. If the context doesn't contain enough information to answer, say: "I don't have enough information in the HR policy to answer that question."
5. Be professional, clear, and helpful.
6. Keep answers concise but complete."""

        user_prompt = f"""Context from HR Policy Document:
{context}

Question: {query}

Answer:"""

        try:
            # Call Groq API
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.3,
                max_tokens=500
            )
            
            answer = response.choices[0].message.content.strip()
            return answer
            
        except Exception as e:
            print(f"❌ Error generating answer: {str(e)}")
            return "Sorry, I encountered an error. Please try again."
