"""
Streamlit Frontend for NovaTech Industries HR Policy Chatbot
Modern, professional UI for HR policy inquiries.
"""

import streamlit as st
import sys
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_path))

from backend.main import answer_hr_query


# ============================================================
# PAGE CONFIGURATION
# ============================================================
st.set_page_config(
    page_title="NovaTech Industries – HR Policy Assistant",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ============================================================
# CUSTOM CSS STYLING - Modern Enterprise Theme
# ============================================================
st.markdown("""
<style>
    /* Global Page Styling */
    .main {
        background-color: #F8FAFC;
        padding: 0;
        overflow-x: hidden;
    }
    
    /* Remove default streamlit padding for full-width header */
    .block-container {
        padding-top: 0rem;
        max-width: 1200px;
    }
    
    /* Full-Width Header Banner - Teal to Purple Gradient */
    /* Using viewport width and negative margins to achieve edge-to-edge design */
    .header-banner {
        background: linear-gradient(90deg, #14B8A6, #8B5CF6);
        padding: 2.5rem 2rem;
        width: 100vw;
        position: relative;
        left: 50%;
        right: 50%;
        margin-left: -50vw;
        margin-right: -50vw;
        margin-top: 1.5rem;
        margin-bottom: 2rem;
        border-radius: 0;
        box-shadow: 0 4px 12px rgba(139, 92, 246, 0.4);
    }
    
    .main-header {
        font-size: 2.8rem;
        color: #FFFFFF;
        text-align: center;
        font-weight: 800;
        margin-bottom: 0.5rem;
        letter-spacing: -0.5px;
    }
    
    .sub-header {
        font-size: 1.2rem;
        color: rgba(255, 255, 255, 0.95);
        text-align: center;
        margin-bottom: 0;
        font-weight: 400;
    }
    
    /* FAQ Section Card */
    .faq-card {
        background: #FFFFFF;
        border-radius: 16px;
        padding: 2rem;
        margin: 2rem 0;
        box-shadow: 0 2px 12px rgba(0,0,0,0.08);
    }
    
    .faq-title {
        color: #0F172A;
        font-size: 1.5rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }
    
    .faq-subtitle {
        color: #64748B;
        font-size: 0.95rem;
        margin-bottom: 1.5rem;
    }
    
    /* FAQ Button Styling */
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        background: #FFFFFF;
        color: #0F172A;
        border: 2px solid #2563EB;
        padding: 14px 18px;
        text-align: left;
        font-size: 0.95rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 2px 6px rgba(37, 99, 235, 0.15);
    }
    
    .stButton>button:hover {
        background: #2563EB;
        color: #FFFFFF;
        border-color: #2563EB;
        transform: translateY(-2px);
        box-shadow: 0 4px 14px rgba(37, 99, 235, 0.35);
    }
    
    /* Chat Container Card */
    .chat-card {
        background: #FFFFFF;
        border-radius: 16px;
        padding: 2rem;
        margin: 2rem 0;
        box-shadow: 0 2px 12px rgba(0,0,0,0.08);
        min-height: 300px;
    }
    
    .chat-title {
        color: #0F172A;
        font-size: 1.5rem;
        font-weight: 700;
        margin-bottom: 1.5rem;
    }
    
    /* User Message Styling */
    [data-testid="stChatMessageContent"] {
        padding: 1rem;
        border-radius: 12px;
    }
    
    /* Custom message styling via markdown classes */
    .user-message {
        background: #2563EB;
        color: #FFFFFF;
        padding: 12px 16px;
        border-radius: 12px;
        margin: 8px 0;
    }
    
    .assistant-message {
        background: #E0E7FF;
        color: #0F172A;
        padding: 12px 16px;
        border-radius: 12px;
        margin: 8px 0;
    }
    
    /* Full-Width Footer Banner - Matching Teal to Purple Gradient */
    /* Positioned at bottom below all content including chat input */
    .footer-banner {
        background: linear-gradient(90deg, #14B8A6, #8B5CF6);
        padding: 1.2rem 2rem;
        width: 100vw;
        position: relative;
        left: 50%;
        right: 50%;
        margin-left: -50vw;
        margin-right: -50vw;
        margin-top: 2rem;
        margin-bottom: 0;
        border-radius: 0;
        text-align: center;
        box-shadow: 0 -4px 12px rgba(139, 92, 246, 0.4);
    }
    
    .footer-text {
        color: #FFFFFF;
        font-size: 0.85rem;
        margin: 0;
        font-weight: 500;
        letter-spacing: 0.3px;
    }
    
    /* Streamlit Native Elements Enhancement */
    .stChatInput {
        border-radius: 12px;
    }
    
    /* Info box styling */
    .stAlert {
        background-color: #EFF6FF;
        border-left: 4px solid #2563EB;
        border-radius: 8px;
    }
    
    /* Subheader styling */
    h2, h3 {
        color: #0F172A;
    }
    
    /* Divider styling */
    hr {
        margin: 2rem 0;
        border-color: #E2E8F0;
    }
    
    /* Sidebar Enhancement */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #F8FAFC 0%, #F1F5F9 100%);
    }
    
    /* Header Menu Buttons - Decorative */
    .header-menu {
        display: flex;
        justify-content: center;
        gap: 1rem;
        margin-top: 1.5rem;
    }
    
    .menu-button {
        background: rgba(255, 255, 255, 0.2);
        color: #FFFFFF;
        padding: 0.6rem 1.5rem;
        border-radius: 8px;
        border: 1px solid rgba(255, 255, 255, 0.3);
        font-size: 0.9rem;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.3s ease;
        backdrop-filter: blur(10px);
    }
    
    .menu-button:hover {
        background: rgba(255, 255, 255, 0.3);
        border-color: rgba(255, 255, 255, 0.5);
        transform: translateY(-2px);
    }
</style>
""", unsafe_allow_html=True)


# ============================================================
# HEADER SECTION
# ============================================================
def render_header():
    """Render the application header with full-width black-to-red gradient banner"""
    st.markdown(
        '''
        <div class="header-banner">
            <div class="main-header">NovaTech Industries – HR Policy Assistant</div>
            <div class="sub-header">Your internal HR policy helpdesk</div>
            <div class="header-menu">
                <div class="menu-button">🏠 Home</div>
                <div class="menu-button">📚 Policies</div>
                <div class="menu-button">💼 HR Portal</div>
                <div class="menu-button">ℹ️ About</div>
                <div class="menu-button">📞 Contact</div>
            </div>
        </div>
        ''',
        unsafe_allow_html=True
    )


# ============================================================
# FREQUENT QUESTIONS SECTION
# ============================================================
def render_frequent_questions():
    """Render the frequently asked questions section with clickable buttons"""
    st.markdown(
        '''
        <div class="faq-card">
            <div class="faq-title">📚 Frequently Asked HR Questions</div>
            <div class="faq-subtitle">Click any question below to get an instant answer</div>
        </div>
        ''',
        unsafe_allow_html=True
    )
    
    # Define 10 frequent HR questions with icons
    frequent_questions = [
        ("📄", "What is the leave policy?"),
        ("⏱️", "How many casual leaves are allowed?"),
        ("🕐", "What is the office timing?"),
        ("🏠", "Is remote work allowed?"),
        ("🆕", "What is the probation period?"),
        ("💼", "How do salary increments work?"),
        ("📅", "What is the attendance policy?"),
        ("⏰", "Are late arrivals penalized?"),
        ("📝", "What is the resignation policy?"),
        ("👶", "Is maternity/paternity leave available?")
    ]
    
    # Display questions in 2 columns for responsive grid
    col1, col2 = st.columns(2)
    
    for idx, (icon, question) in enumerate(frequent_questions):
        with col1 if idx % 2 == 0 else col2:
            if st.button(f"{icon} {question}", key=f"faq_{idx}"):
                # Add question to session state
                st.session_state.messages.append({"role": "user", "content": question})
                
                # Get answer from backend
                with st.spinner("🤔 HR Assistant is thinking..."):
                    answer = answer_hr_query(question)
                
                # Add answer to chat history
                st.session_state.messages.append({"role": "assistant", "content": answer})
                
                # Rerun to update chat display
                st.rerun()


# ============================================================
# CHAT INTERFACE
# ============================================================
def render_chat_interface():
    """Render the chat interface with message history in styled card"""
    st.markdown(
        '''
        <div class="chat-card">
            <div class="chat-title">💬 Chat with HR Assistant</div>
        </div>
        ''',
        unsafe_allow_html=True
    )
    
    # Display chat history
    if len(st.session_state.messages) == 0:
        st.info("👋 Hi! I'm your HR Policy Assistant. Ask me anything about company policies, leave, attendance, or work guidelines.")
    else:
        for message in st.session_state.messages:
            if message["role"] == "user":
                with st.chat_message("user", avatar="👤"):
                    st.markdown(f"**You:** {message['content']}")
            else:
                with st.chat_message("assistant", avatar="🤖"):
                    st.markdown(f"**HR Assistant:** {message['content']}")


# ============================================================
# INPUT SECTION
# ============================================================
def handle_chat_input():
    """Handle user input and generate responses"""
    prompt = st.chat_input("Ask a question about company policies...")
    
    if prompt:
        # Validate input is not empty
        if prompt.strip():
            # Add user message to chat history
            st.session_state.messages.append({"role": "user", "content": prompt})
            
            # Display user message immediately
            with st.chat_message("user", avatar="👤"):
                st.markdown(f"**You:** {prompt}")
            
            # Get and display assistant response
            with st.chat_message("assistant", avatar="🤖"):
                with st.spinner("🤔 HR Assistant is thinking..."):
                    response = answer_hr_query(prompt)
                st.markdown(f"**HR Assistant:** {response}")
            
            # Add assistant response to chat history
            st.session_state.messages.append({"role": "assistant", "content": response})
            
            # Rerun to update the full interface
            st.rerun()


# ============================================================
# FOOTER
# ============================================================
def render_footer():
    """Render the application footer with full-width gradient banner at bottom"""
    st.markdown(
        '''
        <div class="footer-banner">
            <div class="footer-text">© 2026 NovaTech Industries Pvt Ltd | Internal HR System</div>
        </div>
        ''',
        unsafe_allow_html=True
    )


# ============================================================
# SIDEBAR
# ============================================================
def render_sidebar():
    """Render sidebar with information and controls"""
    with st.sidebar:
        st.title("ℹ️ About")
        st.info(
            "**NovaTech Industries HR Policy Assistant**\n\n"
            "This intelligent chatbot provides instant answers to your HR policy questions.\n\n"
            "✅ Leave policies\n"
            "✅ Attendance rules\n"
            "✅ Work timings\n"
            "✅ Benefits & more"
        )
        
        st.markdown("---")
        
        # Clear chat button
        if st.button("🗑️ Clear Chat History", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
        
        st.markdown("---")
        st.caption("💡 **Tip:** Use the frequent questions buttons for quick answers!")
        
        st.markdown("---")
        st.caption("**Powered by AI & RAG Technology**")


# ============================================================
# MAIN APPLICATION
# ============================================================
def main():
    """Main application entry point"""
    # Initialize session state
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Render all UI sections
    render_header()
    render_frequent_questions()
    render_chat_interface()
    handle_chat_input()
    
    # Add spacing before footer to ensure it appears at bottom
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    render_footer()
    render_sidebar()


# Run the application
if __name__ == "__main__":
    main()
