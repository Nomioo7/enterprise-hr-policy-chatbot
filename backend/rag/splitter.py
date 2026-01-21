"""
Text Splitter Module
Splits documents into smaller chunks for better embedding and retrieval.
"""

from langchain_text_splitters import RecursiveCharacterTextSplitter
from typing import List


def split_documents(pages: List[str], chunk_size: int = 1000, chunk_overlap: int = 200) -> List[str]:
    """
    Split document pages into smaller chunks.
    
    Args:
        pages: List of page texts
        chunk_size: Maximum size of each chunk
        chunk_overlap: Overlap between chunks for context
        
    Returns:
        List of text chunks
    """
    # Combine all pages into one text
    full_text = "\n\n".join(pages)
    
    # Create text splitter
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
        separators=["\n\n", "\n", ". ", " ", ""]
    )
    
    # Split the text
    chunks = text_splitter.split_text(full_text)
    
    print(f"✅ Split document into {len(chunks)} chunks")
    return chunks
