"""
PDF Loader Module
Loads HR policy PDF documents and extracts text content.
"""

from pypdf import PdfReader
from typing import List


def load_pdf(file_path: str) -> List[str]:
    """
    Load PDF file and extract text from all pages.
    
    Args:
        file_path: Path to the PDF file
        
    Returns:
        List of text content from each page
    """
    try:
        reader = PdfReader(file_path)
        pages_content = []
        
        for page in reader.pages:
            text = page.extract_text()
            if text.strip():  # Only add non-empty pages
                pages_content.append(text)
        
        print(f"✅ Successfully loaded PDF: {len(pages_content)} pages")
        return pages_content
        
    except Exception as e:
        print(f"❌ Error loading PDF: {str(e)}")
        raise
