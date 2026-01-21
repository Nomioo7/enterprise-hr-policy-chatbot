#!/bin/bash
# Quick Launch Script for HR Policy Chatbot
# Linux/Mac users can run: bash run_chatbot.sh

echo "============================================================"
echo "  NovaTech Industries - HR Policy Chatbot"
echo "============================================================"
echo ""

# Check if virtual environment exists
if [ ! -f "venv/bin/activate" ]; then
    echo "ERROR: Virtual environment not found!"
    echo "Please run: python3 -m venv venv"
    exit 1
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Check if .env has API key
if grep -q "your_groq_api_key_here" .env 2>/dev/null; then
    echo ""
    echo "WARNING: Please add your Groq API key to .env file!"
    echo "Get your key from: https://console.groq.com"
    echo ""
    read -p "Press Enter to continue anyway or Ctrl+C to exit..."
fi

# Check if PDF exists
if [ ! -f "data/hr_policy.pdf" ]; then
    echo ""
    echo "WARNING: hr_policy.pdf not found in data folder!"
    echo "Please add your HR policy PDF."
    echo ""
    read -p "Press Enter to continue anyway or Ctrl+C to exit..."
fi

# Start Streamlit
echo ""
echo "Starting chatbot..."
echo "The browser will open automatically."
echo ""
echo "Access URL: http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the server."
echo "============================================================"
echo ""

streamlit run frontend/streamlit_app.py
