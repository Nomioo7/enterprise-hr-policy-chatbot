# NovaTech Industries - HR Policy RAG Chatbot

A production-ready AI-powered chatbot that answers HR policy questions using Retrieval-Augmented Generation (RAG) technology. The chatbot provides accurate, policy-based answers and denies non-HR related questions.

## 🎯 Features

- **HR-Only Responses**: Answers only questions related to HR policies, leaves, salary, attendance, and company rules
- **RAG Pipeline**: Uses embeddings + FAISS vector database + Groq LLM for accurate answers
- **Smart Denial**: Automatically rejects non-HR questions with a professional message
- **Frequent Questions**: 10 clickable common HR questions for quick access
- **Clean UI**: Simple Streamlit interface - no login, no authentication required
- **Professional Branding**: NovaTech Industries Pvt Ltd themed interface

## 🛠️ Tech Stack

- **Backend**: Python with modular RAG architecture
- **Frontend**: Streamlit - Interactive web interface
- **LLM**: Groq API (llama-3.3-70b-versatile)
- **RAG Framework**: LangChain
- **Embeddings**: Sentence Transformers (all-MiniLM-L6-v2)
- **Vector DB**: FAISS - Efficient similarity search
- **PDF Processing**: PyPDF - Extract text from documents

## 📁 Project Structure

```
Hr Project/
│
├── venv/                    # Virtual environment
│
├── data/
│   └── hr_policy.pdf        # YOUR HR policy document (REQUIRED)
│
├── backend/
│   ├── main.py              # 🔥 Main orchestration (connects everything)
│   └── rag/
│       ├── loader.py        # PDF loading
│       ├── splitter.py      # Text chunking
│       ├── embeddings.py    # Embedding model
│       ├── vectorstore.py   # FAISS vector database
│       ├── retriever.py     # Document retrieval
│       └── chain.py         # RAG chain with Groq LLM
│
├── frontend/
│   └── streamlit_app.py     # Streamlit UI
│
├── .env                     # Environment variables
├── requirements.txt         # Python dependencies
└── README.md                # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.12+ installed
- Groq API key ([Get it here](https://console.groq.com))
- An HR policy PDF document

### Step 1: Activate Virtual Environment

The virtual environment is already created. Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### Step 2: Set Up Environment Variables

1. Open [.env](d:/Hr%20Project/.env) file
2. Add your Groq API key:

```env
GROQ_API_KEY=your_actual_groq_api_key_here
```

### Step 3: Add Your HR Policy PDF

1. Place your HR policy PDF in the `data/` folder
2. **Rename it to**: `hr_policy.pdf`

**Important:** The PDF must be named exactly `hr_policy.pdf`

### Step 4: Run the Chatbot

From the project root directory:

```bash
streamlit run frontend/streamlit_app.py
```

The chatbot will:
1. Load your HR policy PDF
2. Create embeddings and vector database (first time only)
3. Start the Streamlit server
4. Open your browser automatically

**Access at:** `http://localhost:8501`

## 💡 How It Works

### RAG Pipeline

1. **Load PDF**: Extracts text from `data/hr_policy.pdf`
2. **Split Text**: Breaks document into chunks (1000 chars with 200 overlap)
3. **Create Embeddings**: Converts chunks to vectors using sentence-transformers
4. **Store in FAISS**: Saves embeddings in vector database for fast retrieval
5. **User Query**: When user asks a question:
   - Query is embedded
   - Top 3 relevant chunks are retrieved
   - Context + question sent to Groq LLM
   - LLM generates answer based only on context
6. **Smart Filtering**: Denies non-HR questions automatically

### First Run vs. Subsequent Runs

**First Run:**
- Processes PDF → Creates embeddings → Saves to `faiss_index.index` and `faiss_index.pkl`
- Takes ~30-60 seconds depending on PDF size

**Subsequent Runs:**
- Loads pre-built vector database instantly
- Starts in ~5 seconds

## 📋 Frequent Questions

The chatbot displays 10 common HR questions:

1. What is the leave policy?
2. How many casual leaves are allowed?
3. What is the office timing?
4. Is remote work allowed?
5. What is the probation period?
6. How do salary increments work?
7. What is the attendance policy?
8. Are late arrivals penalized?
9. What is the resignation policy?
10. Is maternity/paternity leave available?

Click any question to instantly get an answer!

## 🔒 HR-Only Responses

The chatbot **only** answers questions about:
- HR policies
- Company rules
- Leaves (casual, sick, maternity, etc.)
- Salary and benefits
- Attendance and timing
- Probation and resignation
- Workplace behavior and guidelines

**Non-HR questions are automatically rejected:**

❌ "What's the weather today?"  
→ "Sorry, I can only answer questions related to NovaTech Industries HR policies."

❌ "Tell me a joke"  
→ "Sorry, I can only answer questions related to NovaTech Industries HR policies."

## 🎨 Customization

### Change Company Name

Edit [frontend/streamlit_app.py](d:/Hr%20Project/frontend/streamlit_app.py):
- Line 22: Update header text
- Line 23: Update subtitle

Edit [backend/rag/chain.py](d:/Hr%20Project/backend/rag/chain.py):
- Line 28: Update company name in system prompt
- Line 33: Update denial message

### Change LLM Model

Edit [backend/rag/chain.py](d:/Hr%20Project/backend/rag/chain.py) Line 15:
```python
def __init__(self, groq_api_key: str, model_name: str = "llama-3.3-70b-versatile"):
```

Available Groq models:
- `llama-3.3-70b-versatile` (default, best quality)
- `llama-3.1-8b-instant` (faster, lower cost)
- `mixtral-8x7b-32768` (alternative)

### Adjust Retrieval Count

Edit [backend/main.py](d:/Hr%20Project/backend/main.py) Line 136:
```python
relevant_docs = self.retriever.retrieve(question, k=3)  # Change k=3 to k=5 for more context
```

## 🧪 Testing

Test the backend directly:

```bash
cd backend
python main.py
```

This will run a few test questions and show results in the terminal.

## 🐛 Troubleshooting

### "GROQ_API_KEY not found"
- Check your [.env](d:/Hr%20Project/.env) file
- Ensure no spaces: `GROQ_API_KEY=your_key_here`
- Restart the application

### "HR Policy PDF not found"
- Ensure PDF is in `data/` folder
- Must be named exactly: `hr_policy.pdf`
- Check file isn't corrupted

### "Embedding model download slow"
- First run downloads ~80MB model from HuggingFace
- Subsequent runs use cached model
- Check internet connection

### Port already in use
```bash
streamlit run frontend/streamlit_app.py --server.port 8502
```

## 📦 Dependencies

All dependencies are in [requirements.txt](d:/Hr%20Project/requirements.txt) and already installed:

- `fastapi` - Web framework
- `streamlit` - Frontend UI
- `langchain` - RAG orchestration
- `groq` - LLM API client
- `sentence-transformers` - Embeddings
- `faiss-cpu` - Vector database
- `pypdf` - PDF processing
- `python-dotenv` - Environment variables

## 🔄 Updating the HR Policy

To update the HR policy document:

1. Replace `data/hr_policy.pdf` with new PDF
2. Delete old vector database:
   - `faiss_index.index`
   - `faiss_index.pkl`
3. Run the chatbot again - it will rebuild the database

## 📊 Performance

- **Retrieval Speed**: ~100ms per query
- **LLM Response**: ~1-3 seconds (depends on Groq API)
- **Memory Usage**: ~500MB (including model)
- **Startup Time**: 5s (cached) / 60s (first time)

## 🤝 Contributing

This is a learning project for production-style RAG systems. Feel free to:
- Experiment with different LLMs
- Try ChromaDB instead of FAISS
- Add more features (chat history export, feedback, etc.)

## 📄 License

This project is for educational purposes.

---

## 🎯 Key Files Explained

- [backend/main.py](d:/Hr%20Project/backend/main.py) - **Start here!** Main entry point, connects all components
- [frontend/streamlit_app.py](d:/Hr%20Project/frontend/streamlit_app.py) - UI logic and chat interface
- [backend/rag/chain.py](d:/Hr%20Project/backend/rag/chain.py) - Groq LLM integration and prompt engineering
- [backend/rag/vectorstore.py](d:/Hr%20Project/backend/rag/vectorstore.py) - FAISS database management

---

**Built with ❤️ for NovaTech Industries Pvt Ltd**

**Note**: Remember to never commit your `.env` file with actual API keys to version control!
