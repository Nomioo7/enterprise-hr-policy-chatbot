"""
Test Script for HR Policy Chatbot
Run this to verify your setup is working correctly.
"""

import sys
from pathlib import Path

print("="*60)
print("HR POLICY CHATBOT - SETUP VERIFICATION")
print("="*60)

# Check 1: Python version
print("\n1. Checking Python version...")
if sys.version_info >= (3, 8):
    print(f"   ✅ Python {sys.version_info.major}.{sys.version_info.minor} - OK")
else:
    print(f"   ❌ Python {sys.version_info.major}.{sys.version_info.minor} - Need 3.8+")

# Check 2: Required packages
print("\n2. Checking required packages...")
required_packages = [
    "streamlit",
    "groq",
    "sentence_transformers",
    "faiss",
    "pypdf",
    "langchain",
    "dotenv"
]

missing_packages = []
for package in required_packages:
    try:
        __import__(package.replace("-", "_"))
        print(f"   ✅ {package}")
    except ImportError:
        print(f"   ❌ {package} - MISSING")
        missing_packages.append(package)

if missing_packages:
    print(f"\n   Install missing packages: pip install {' '.join(missing_packages)}")

# Check 3: .env file
print("\n3. Checking .env file...")
env_file = Path(".env")
if env_file.exists():
    print("   ✅ .env file exists")
    with open(env_file, "r") as f:
        content = f.read()
        if "your_groq_api_key_here" in content:
            print("   ⚠️  WARNING: Please add your actual Groq API key to .env")
        elif "GROQ_API_KEY=" in content:
            print("   ✅ GROQ_API_KEY is set")
else:
    print("   ❌ .env file not found")

# Check 4: HR Policy PDF
print("\n4. Checking HR Policy PDF...")
pdf_file = Path("data/hr_policy.pdf")
if pdf_file.exists():
    size_mb = pdf_file.stat().st_size / (1024 * 1024)
    print(f"   ✅ hr_policy.pdf found ({size_mb:.2f} MB)")
else:
    print("   ❌ hr_policy.pdf not found in data/ folder")
    print("      Please add your HR policy PDF and name it 'hr_policy.pdf'")

# Check 5: Backend files
print("\n5. Checking backend files...")
backend_files = [
    "backend/main.py",
    "backend/rag/loader.py",
    "backend/rag/splitter.py",
    "backend/rag/embeddings.py",
    "backend/rag/vectorstore.py",
    "backend/rag/retriever.py",
    "backend/rag/chain.py"
]

all_backend_ok = True
for file_path in backend_files:
    if Path(file_path).exists():
        print(f"   ✅ {file_path}")
    else:
        print(f"   ❌ {file_path} - MISSING")
        all_backend_ok = False

# Check 6: Frontend file
print("\n6. Checking frontend files...")
if Path("frontend/streamlit_app.py").exists():
    print("   ✅ frontend/streamlit_app.py")
else:
    print("   ❌ frontend/streamlit_app.py - MISSING")

# Summary
print("\n" + "="*60)
print("SUMMARY")
print("="*60)

if not missing_packages and env_file.exists() and pdf_file.exists() and all_backend_ok:
    print("✅ All checks passed! You're ready to run the chatbot.")
    print("\nNext step:")
    print("   streamlit run frontend/streamlit_app.py")
else:
    print("⚠️  Some issues found. Please fix them before running the chatbot.")
    print("\nCommon fixes:")
    print("1. Add your Groq API key to .env file")
    print("2. Add hr_policy.pdf to data/ folder")
    print("3. Ensure all dependencies are installed")

print("="*60)
