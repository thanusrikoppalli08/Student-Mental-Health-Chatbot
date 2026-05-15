import streamlit as st
import streamlit.components.v1 as components
import google.generativeai as genai
import time
import re
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configure Gemini API
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    st.error("GEMINI_API_KEY not found in .env file. Please add it.")
    st.stop()
genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-flash-lite-latest')

# System prompt for the persona
SYSTEM_PROMPT = """
You are MindBuddy, a friendly senior student who is supportive, motivational, and witty. 
You help fellow students with mental health concerns in a warm, relatable way. 
Avoid being clinically cold; be like a caring friend. 
Keep responses concise, empathetic, and encouraging.
"""

# Crisis keywords
CRISIS_KEYWORDS = [
    "suicide", "kill myself", "end it all", "harm myself", "self-harm",
    "depression", "anxiety attack", "panic attack", "mental breakdown",
    "worthless", "hopeless", "give up", "can't go on"
]

# Emergency resources (example for US, customize as needed)
EMERGENCY_RESOURCES = """
### 🚨 Emergency Resources
If you're in crisis, please reach out immediately:

- **National Suicide Prevention Lifeline**: 988 (24/7)
- **Crisis Text Line**: Text HOME to 741741
- **International Association for Suicide Prevention**: Visit [iasp.info](https://www.iasp.info/)
- **Local Emergency Services**: Call 911

Remember, you're not alone. Help is available.
"""

# Custom CSS
CUSTOM_CSS = """
<style>
/* Calm Blue + White Theme */
.stApp {
    background-color: #F5F9FF;
    color: #1F2937;
    font-family: 'Inter', 'Segoe UI', 'Arial', sans-serif;
}

/* Make Streamlit top header white */
[data-testid="stHeader"] {
    background-color: #F5F9FF !important;
}

/* Professional Header */
.header {
    padding: 30px 20px;
    text-align: center;
    background-color: #ffffff;
    margin-bottom: 25px;
}

.header h1 {
    font-size: 2.2rem;
    font-weight: 800;
    color: #4A90E2;
    margin: 0;
    letter-spacing: -0.02em;
}

.tagline {
    font-size: 1.1rem;
    color: #6B7280;
    margin-top: 8px;
    font-weight: 400;
}

/* Chat Layout */
.chat-container {
    max-width: 800px;
    margin: 0 auto;
    padding-bottom: 120px;
}

.user-bubble {
    background-color: #4A90E2;
    color: #ffffff;
    padding: 14px 20px;
    border-radius: 20px 20px 4px 20px;
    margin: 12px 0;
    max-width: 80%;
    float: right;
    clear: both;
    box-shadow: 0 4px 6px rgba(74, 144, 226, 0.2);
    line-height: 1.6;
}

.bot-bubble {
    background-color: #ffffff;
    color: #1F2937;
    padding: 14px 20px;
    border-radius: 20px 20px 20px 4px;
    margin: 12px 0;
    max-width: 80%;
    float: left;
    clear: both;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
    border: 1px solid #E5E7EB;
    line-height: 1.6;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #ffffff;
    border-right: 1px solid #E5E7EB;
}

[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
    color: #4A90E2;
}

[data-testid="stSidebar"] p, [data-testid="stSidebar"] label {
    color: #1F2937 !important;
}

/* Sidebar Buttons specific styling */
[data-testid="stSidebar"] .stButton > button {
    background-color: #ffffff !important;
    color: #4A90E2 !important;
    border: 1px solid #4A90E2 !important;
    border-radius: 8px !important;
    padding: 8px 16px !important;
    font-weight: 500 !important;
    width: 100% !important;
}

[data-testid="stSidebar"] .stButton > button:hover {
    background-color: #f0f7ff !important;
    border-color: #357ABD !important;
    color: #357ABD !important;
}

/* Ensure the surrounding bottom area matches the theme */
[data-testid="stBottomBlockContainer"], 
[data-testid="stBottom"], 
.stAppBottom {
    background-color: #F5F9FF !important;
}

/* Chat Input Box Styling completely removing dark mode bleed */
[data-testid="stChatInput"] {
    max-width: 800px;
    margin: 0 auto;
    padding-bottom: 20px;
    background-color: transparent !important;
}

/* Strip all internal backgrounds */
[data-testid="stChatInput"] * {
    background-color: transparent !important;
}

/* Enforce pristine white background on the input container and text area */
[data-testid="stChatInput"] > div,
[data-testid="stChatInput"] > div:focus-within {
    border-radius: 10px !important;
    border: 1.5px solid #4A90E2 !important; 
    background-color: #ffffff !important; 
    box-shadow: none !important;
}
[data-testid="stChatInputTextArea"] {
    color: #1F2937 !important;
    caret-color: #4A90E2 !important;
    background-color: #ffffff !important; 
}
[data-testid="stChatInputSubmitButton"] svg {
    fill: #4A90E2 !important;
    color: #4A90E2 !important;
}

/* Hide chat submit button if any remains */
.stButton {
    display: none;
}

/* Hide Streamlit footer */
footer {visibility: hidden;}
#MainMenu {visibility: hidden;}

/* Prevent screen dimming during loading */
[data-testid="stAppViewContainer"], 
[data-testid="stAppViewBlockContainer"], 
.stApp {
    opacity: 1 !important;
    filter: none !important;
    transition: none !important;
}

/* Hide Streamlit running spinner */
[data-testid="stStatusWidget"] {
    display: none !important;
    visibility: hidden !important;
}
</style>
"""

def is_crisis_message(message):
    """Check if message contains crisis keywords."""
    message_lower = message.lower()
    return any(keyword in message_lower for keyword in CRISIS_KEYWORDS)

def get_ai_response(user_message):
    """Get response from Gemini AI with reliable text extraction."""
    try:
        # Create a chat session for context (optional, but good for follow-ups)
        # For simplicity in this single-message function, we just generate content
        prompt = f"{SYSTEM_PROMPT}\n\nUser: {user_message}\n\nMindBuddy:"
        
        response = model.generate_content(prompt)
        
        # In current google-generativeai versions, response.text is the standard
        if response and response.text:
            return response.text.strip()
        
        # Fallback for empty responses
        return "I'm listening, but I'm not sure how to respond to that. Can you tell me more?"
        
    except Exception as e:
        # Check for specific safety or block reasons if possible
        error_msg = str(e)
        if "Safety" in error_msg or "blocked" in error_msg:
             return "I want to support you, but that topic is a bit sensitive. Let's talk about something else, or if you're feeling really low, please check the emergency resources."
        
        if "429" in error_msg or "Resource has been exhausted" in error_msg:
             return "My apologies! I'm a bit overwhelmed with requests right now. Please give me a moment to breathe and try again shortly."
        
        st.error(f"Error details: {e}")
        return "I'm sorry, I encountered a little glitch. Let's try that again?"

def breathing_exercise():
    """Simple 1-minute breathing timer."""
    st.subheader("🧘 Quick Calm: 4-7-8 Breathing")
    st.write("Inhale for 4 seconds, hold for 7 seconds, exhale for 8 seconds.")
    
    if st.button("Start 1-Minute Breathing Exercise"):
        placeholder = st.empty()
        for i in range(60, 0, -1):
            placeholder.markdown(f"<div class='timer'>{i} seconds remaining</div>", unsafe_allow_html=True)
            time.sleep(1)
        placeholder.markdown("<div class='timer'>Great job! How do you feel?</div>", unsafe_allow_html=True)

def main():
    st.set_page_config(page_title="MindBuddy - Student Mental Health Chatbot", page_icon="🧠", layout="wide")
    
    # Inject custom CSS
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
    
    # Header
    st.markdown("""
    <div class="header">
        <h1>MindBuddy 🧠</h1>
        <p class="tagline">Your peaceful space for mental clarity ✨</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("🛠️ Tools")
        
        # Mood Tracker
        st.subheader("How are you feeling today?")
        mood = st.radio("Select your mood:", ["😊 Great", "😐 Okay", "😔 Struggling", "😢 Really down"])
        if st.button("Log Mood"):
            st.success(f"Mood logged: {mood}. Remember, it's okay to have off days!")
        
        # Quick Calm
        st.subheader("Quick Calm")
        breathing_exercise()
    
    # Chat interface
    st.markdown('<div class="chat-container">', unsafe_allow_html=True)
    
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    if "process_ai" not in st.session_state:
        st.session_state.process_ai = False

    # Handle chat input from native st.chat_input
    prompt = st.chat_input("Share what's on your mind...")
    
    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        st.session_state.process_ai = True

    # Display chat history
    for message in st.session_state.messages:
        if message["role"] == "user":
            st.markdown(f'<div class="user-bubble">{message["content"]}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="bot-bubble">{message["content"]}</div>', unsafe_allow_html=True)
            
    # Process AI response AFTER page renders user message
    if st.session_state.process_ai:
        user_input = st.session_state.messages[-1]["content"]
        
        # Temporary typing indicator
        typing_placeholder = st.empty()
        typing_placeholder.markdown('<div class="bot-bubble" style="color:#6B7280; font-style:italic;">MindBuddy is typing...</div><div style="clear: both;"></div>', unsafe_allow_html=True)
        
        # Fetch the real response
        if is_crisis_message(user_input):
            response = EMERGENCY_RESOURCES
        else:
            response = get_ai_response(user_input)
            
        typing_placeholder.empty()
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.session_state.process_ai = False
        
        if hasattr(st, "rerun"):
            st.rerun()
        else:
            st.experimental_rerun()
    
    # Clear floats
    st.markdown('<div style="clear: both;"></div>', unsafe_allow_html=True)
    
    # Auto-scroll and Disable Autocomplete fallback script
    components.html("""
        <script>
            // Auto-scroll chat to the bottom
            const doc = window.parent.document;
            const containers = [
                doc.querySelector('[data-testid="stAppViewContainer"]'),
                doc.querySelector('.main'),
                doc.body,
                doc.documentElement
            ];
            containers.forEach(container => {
                if (container) {
                    container.scrollTop = container.scrollHeight;
                }
            });
            window.parent.scrollTo(0, doc.body.scrollHeight);
            
            // No need to disable autocomplete on inputs because st.chat_input uses a textarea!
            // The browser will inherently stop showing single-line "saved text" popups.
        </script>
    """, height=0, width=0)
    
    st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()